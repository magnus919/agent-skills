"""Exercise the actual CLI pipeline on distinguishable audio and moving video."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.skipif(
    not all(shutil.which(x) for x in ("ffmpeg", "ffprobe")), reason="needs FFmpeg tools"
)


def cli(name, *args, status=0):
    result = subprocess.run(
        [sys.executable, Path(__file__).with_name(name), *args],
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == status, (result.stdout, result.stderr)
    return json.loads(result.stdout)


def test_edit_evidence(tmp_path):
    source = tmp_path / "two tracks.mkv"
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-n",
            "-f",
            "lavfi",
            "-i",
            "testsrc2=s=160x90:r=25:d=4",
            "-f",
            "lavfi",
            "-i",
            "sine=f=440:r=48000:d=4",
            "-f",
            "lavfi",
            "-i",
            "sine=f=880:r=48000:d=4",
            "-map",
            "0:v",
            "-map",
            "1:a",
            "-map",
            "2:a",
            "-filter:a:1",
            "volume=0.25",
            "-c:v",
            "ffv1",
            "-c:a",
            "pcm_s16le",
            source,
        ],
        check=True,
        timeout=30,
    )
    cli("media-intake", source, "--json")
    first = cli("audio-inspect", source, "--measure-clipping")
    second = cli("audio-inspect", source, "--audio-track", "1", "--measure-clipping")
    assert second["audio_selection"] == {"map": "0:a:1", "stream_index": 2}
    assert first["analysis"]["clipping"]["peak_level_dbfs"] - second["analysis"]["clipping"][
        "peak_level_dbfs"
    ] == pytest.approx(12, abs=0.1)
    for invalid in ("-1", "2"):
        cli("audio-inspect", source, "--audio-track", invalid, status=2)
    doc = {
        "schema_version": 1,
        "sources": [{"asset_id": "a", "source": str(source), "duration": 4}],
        "events": [
            {
                "asset_id": "a",
                "stream_refs": ["0:v:0", f"0:a:{track}"],
                "in": start,
                "out": start + 1,
                "treatment": {"audio_fade": {"direction": "out", "duration": 0.4, "curve": "tri"}},
            }
            for track, start in [(1, 0), (0, 2)]
        ],
        "output": {
            "mapping": ["video", "audio"],
            "video": {"codec": "ffv1"},
            "audio": {"codec": "pcm_s16le"},
            "expected_duration": 2,
        },
    }
    approved = tmp_path / "approved.json"
    approved.write_text(json.dumps(doc))
    for mistake, failed in [
        ("none", []),
        ("track", ["0:a:1"]),
        ("fade", ["0:a:1"]),
        ("cut", ["0:v:0"]),
    ]:
        variant = json.loads(approved.read_text())
        event = variant["events"][0]
        if mistake == "track":
            event["stream_refs"][1] = "0:a:0"
        if mistake == "fade":
            del event["treatment"]
        if mistake == "cut":
            event.update({"in": 1, "out": 2})
        edit = tmp_path / "variant.json"
        edit.write_text(json.dumps(variant))
        master = tmp_path / f"{mistake}.mkv"
        plan = cli("render-edl", edit, "--output", master)
        subprocess.run(plan["argv"], check=True, capture_output=True, timeout=30)
        result = cli("verify-edits", approved, master, status=int(bool(failed)))
        assert [c["stream"] for c in result["checks"] if not c["match"]] == failed
        assert len(result["checks"]) == 5
    assert cli("verify-edits", approved, tmp_path / "missing", status=2)["verdict"] == "BLOCKED"
    lossy = tmp_path / "delivery.mkv"
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-n",
            "-i",
            tmp_path / "none.mkv",
            "-c:v",
            "copy",
            "-c:a",
            "aac",
            lossy,
        ],
        check=True,
        timeout=30,
    )
    blocked = cli("verify-edits", approved, lossy, status=2)
    assert blocked["verdict"] == "BLOCKED"
    assert "pcm_s16le" in blocked["reason"]

    for override, reason in [
        ({"audio": {"codec": "aac"}}, "declared codec"),
        ({"mapping": ["video"]}, "inventory"),
    ]:
        changed = json.loads(approved.read_text())
        changed["output"].update(override)
        if "mapping" in override:
            for part in changed["events"]:
                part.pop("treatment")
        edit.write_text(json.dumps(changed))
        assert reason in cli("verify-edits", edit, tmp_path / "none.mkv", status=2)["reason"]
    offset = tmp_path / "offset.mkv"
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-n",
            "-i",
            source,
            "-map",
            "0",
            "-c",
            "copy",
            "-output_ts_offset",
            "1",
            offset,
        ],
        check=True,
        timeout=30,
    )
    shifted = json.loads(approved.read_text())
    shifted["sources"][0]["source"] = str(offset)
    edit.write_text(json.dumps(shifted))
    assert cli("verify-edits", edit, tmp_path / "none.mkv")["verdict"] == "PASS"

    repacked = tmp_path / "repacked.mkv"
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-n",
            "-i",
            tmp_path / "none.mkv",
            "-c:v",
            "copy",
            "-af",
            "asetnsamples=n=997:p=0",
            "-c:a",
            "pcm_s16le",
            repacked,
        ],
        check=True,
        timeout=30,
    )
    assert cli("verify-edits", approved, repacked)["verdict"] == "PASS"

    for start in (0.01, 0.000001):
        offgrid = json.loads(approved.read_text())
        offgrid["events"][0].update({"in": start, "out": 1 + start})
        edit.write_text(json.dumps(offgrid))
        assert cli("verify-edits", edit, tmp_path / "none.mkv", status=2)["verdict"] == "BLOCKED"
    short = json.loads(approved.read_text())
    short["events"].pop()
    short["output"].update(expected_duration=1, tolerance_seconds=1)
    edit.write_text(json.dumps(short))
    assert "trailing video" in cli("verify-edits", edit, tmp_path / "none.mkv", status=2)["reason"]
    manifest = tmp_path / "list.ffconcat"
    manifest.write_text("ffconcat version 1.0\nfile none.mkv\n")
    assert cli("verify-edits", approved, manifest, status=2)["verdict"] == "BLOCKED"
    for key, value in [("sample_rate", 24000), ("channel_layout", "stereo")]:
        mismatch = json.loads(approved.read_text())
        mismatch["output"]["audio"][key] = value
        edit.write_text(json.dumps(mismatch))
        assert (
            "audio format" in cli("verify-edits", edit, tmp_path / "none.mkv", status=2)["reason"]
        )


@pytest.mark.parametrize("length", ["1", "1.99998"])
def test_matching_short_audio_is_incomplete(tmp_path, length):
    source = tmp_path / "short.mkv"
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-n",
            "-f",
            "lavfi",
            "-i",
            "testsrc2=s=160x90:r=25:d=2",
            "-f",
            "lavfi",
            "-i",
            f"sine=r=48000:d={length}",
            "-c:v",
            "ffv1",
            "-c:a",
            "pcm_s16le",
            source,
        ],
        check=True,
        timeout=30,
    )
    edit = tmp_path / "edit.json"
    edit.write_text(
        json.dumps(
            {
                "schema_version": 1,
                "sources": [{"asset_id": "a", "source": str(source), "duration": 2}],
                "events": [{"asset_id": "a", "stream_refs": ["0:v:0", "0:a:0"], "in": 0, "out": 2}],
                "output": {"mapping": ["video", "audio"]},
            }
        )
    )
    result = cli("verify-edits", edit, source, status=2)
    assert "incomplete a:0 coverage" in result["reason"]
