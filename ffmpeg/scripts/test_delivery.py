"""Short synthetic checks for documented commands."""

import json
import shutil
import subprocess

import pytest

pytestmark = pytest.mark.skipif(
    not all(shutil.which(name) for name in ("ffmpeg", "ffprobe")), reason="needs FFmpeg tools"
)


def encode(*args):
    return subprocess.run(
        ["ffmpeg", "-v", "error", "-nostdin", "-n", *args], capture_output=True, check=True
    ).stdout


def probe(path, *args):
    return json.loads(
        subprocess.check_output(["ffprobe", "-v", "error", "-of", "json", *args, path])
    )


@pytest.mark.parametrize("rate", [44100, 48000])
def test_delivery_rate(rate):
    pcm = encode(
        "-f",
        "lavfi",
        "-i",
        f"sine=r={rate}:d=1",
        "-af",
        "aformat=sample_rates=48000",
        "-f",
        "s16le",
        "-",
    )
    assert len(pcm) == 48000 * 2


def test_video_without_sound():
    encode(
        "-xerror",
        "-f",
        "lavfi",
        "-i",
        "testsrc2=d=0.2",
        "-map",
        "0:V?",
        "-map",
        "0:a?",
        "-f",
        "null",
        "-",
    )


def test_vfr_clock(tmp_path):
    def times(mode):
        path = tmp_path / (mode + ".mkv")
        encode(
            "-f",
            "lavfi",
            "-i",
            "testsrc2=s=64x64:r=10:d=1",
            "-vf",
            "select='not(eq(n,4))'",
            "-fps_mode",
            mode,
            "-c:v",
            "ffv1",
            path,
        )
        frames = probe(path, "-show_frames", "-show_entries", "frame=best_effort_timestamp_time")
        return [round(float(f["best_effort_timestamp_time"]) * 10) for f in frames["frames"]]

    assert times("passthrough") == [0, 1, 2, 3, 5, 6, 7, 8, 9]
    assert times("cfr") == list(range(10))


def test_alternate_audio(tmp_path):
    source = tmp_path / "dual.mkv"
    encode(
        "-f",
        "lavfi",
        "-i",
        "sine=440:d=1",
        "-f",
        "lavfi",
        "-i",
        "sine=880:d=1",
        "-map",
        "0:a",
        "-map",
        "1:a",
        "-c:a",
        "aac",
        "-metadata:s:a:0",
        "language=eng",
        "-metadata:s:a:1",
        "language=spa",
        source,
    )
    output = tmp_path / "dual.mp4"
    encode(
        "-i",
        source,
        "-map",
        "0:a:1",
        "-map",
        "0:a:0",
        "-c",
        "copy",
        "-disposition:a:0",
        "default",
        "-disposition:a:1",
        "0",
        output,
    )
    tracks = probe(output, "-show_streams")["streams"]
    assert [(s["tags"]["language"], s["disposition"]["default"]) for s in tracks] == [
        ("spa", 1),
        ("eng", 0),
    ]


def test_two_pass(tmp_path):
    if "libx264 " not in subprocess.check_output(
        ["ffmpeg", "-hide_banner", "-encoders"], text=True
    ):
        pytest.skip("no x264")
    output = tmp_path / "small.mp4"
    common = [
        "-f",
        "lavfi",
        "-i",
        "testsrc2=s=160x120:d=2:r=25",
        "-map",
        "0:V:0",
        "-c:v",
        "libx264",
        "-b:v",
        "120k",
        "-passlogfile",
        tmp_path / "private",
    ]
    encode(*common, "-pass", "1", "-f", "null", "-")
    encode(*common, "-pass", "2", output)
    assert output.stat().st_size <= 50000
    assert float(probe(output, "-show_format")["format"]["duration"]) == 2
    encode(
        "-i",
        output,
        *common[:4],
        "-filter_complex",
        "[0:v][1:v]ssim=shortest=1[q]",
        "-map",
        "[q]",
        "-f",
        "null",
        "-",
    )


def test_display_geometry(tmp_path):
    path = tmp_path / "portrait.mkv"
    encode(
        "-f",
        "lavfi",
        "-i",
        "testsrc2=s=720x576:d=0.1",
        "-vf",
        "setsar=16/15,scale=768:576,setsar=1,transpose=clock",
        "-c:v",
        "ffv1",
        path,
    )
    stream = probe(path, "-show_streams")["streams"][0]
    assert (stream["width"], stream["height"], stream["sample_aspect_ratio"]) == (576, 768, "1:1")


def test_linear_ramp():
    import struct

    plane = struct.pack("<16f", *([0.0, 0.25, 1.0, 4.0] * 4))
    result = subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-f",
            "rawvideo",
            "-s",
            "4x4",
            "-pix_fmt",
            "gbrpf32le",
            "-i",
            "-",
            "-vf",
            "tonemap=tonemap=mobius:peak=4:desat=0",
            "-f",
            "rawvideo",
            "-",
        ],
        input=plane * 3,
        capture_output=True,
        check=True,
    )
    a, b, c, d = struct.unpack_from("<4f", result.stdout)
    assert a < b < c < d <= 1.001


def test_measured_normalization(tmp_path):
    import math

    def measure(args, extra="", output=None):
        target = ["-ar", "48000", "-c:a", "aac", output] if output else ["-f", "null", "-"]
        log = subprocess.check_output(
            [
                "ffmpeg",
                "-n",
                "-nostats",
                *args,
                "-map",
                "0:a:0",
                "-af",
                "loudnorm=I=-16:LRA=11:TP=-1.5:print_format=json" + extra,
                *target,
            ],
            stderr=subprocess.STDOUT,
            text=True,
        )
        return json.JSONDecoder().raw_decode(log[log.rindex("{") :])[0]

    source = ["-f", "lavfi", "-i", "sine=d=10,volume='if(lt(t,5),0.5,1)':eval=frame"]
    data = measure(source)
    output = tmp_path / "mix.m4a"
    extra = "".join(
        f":measured_{k}={data['input_'+k.lower()]}" for k in ("I", "LRA", "TP", "thresh")
    )
    second = measure(source, extra + ":linear=true:offset=" + data["target_offset"], output)
    assert 0 < float(data["input_lra"]) < 11
    assert second["normalization_type"] == "linear"
    assert measure(source, extra + ":linear=true:LRA=1")["normalization_type"] == "dynamic"
    decoded = measure(["-i", output])
    assert abs(float(decoded["input_i"]) + 16) < 1
    assert float(decoded["input_tp"]) <= -1.5
    silence = measure(["-f", "lavfi", "-i", "anullsrc=d=2"])
    assert not math.isfinite(float(silence["input_i"]))


def test_packet_roundtrip(tmp_path):
    if "libx264 " not in subprocess.check_output(
        ["ffmpeg", "-hide_banner", "-encoders"], text=True
    ):
        pytest.skip("no x264")
    src, ts, out = [tmp_path / name for name in ("source.mp4", "transport.ts", "return.mp4")]
    encode(
        "-f",
        "lavfi",
        "-i",
        "testsrc2=s=96x64:d=1",
        "-f",
        "lavfi",
        "-i",
        "sine=d=1",
        "-c:v",
        "libx264",
        "-c:a",
        "aac",
        src,
    )
    encode("-i", src, "-map", "0:v", "-map", "0:a", "-c", "copy", "-bsf:v", "h264_mp4toannexb", ts)
    encode("-i", ts, "-map", "0:v", "-map", "0:a", "-c", "copy", "-bsf:a", "aac_adtstoasc", out)

    def decoded(path):
        return encode("-xerror", "-i", path, "-map", "0:v", "-f", "hash", "-")

    assert decoded(src) == decoded(out)

    def timing(path):
        frames = probe(path, "-show_frames", "-show_entries", "frame=media_type,pts_time")["frames"]
        video = [float(f["pts_time"]) for f in frames if f["media_type"] == "video"]
        audio = next(float(f["pts_time"]) for f in frames if f["media_type"] == "audio")
        return [t - video[0] for t in video], audio - video[0]

    before, initial_offset = timing(src)
    after, final_offset = timing(out)
    assert after == pytest.approx(before, abs=0.001)
    # Losing the MP4 edit list in TS can expose one 1024-sample AAC priming frame.
    assert initial_offset - 1024 / 44100 - 0.001 <= final_offset <= initial_offset + 0.001
    assert abs(float(probe(out, "-show_format")["format"]["duration"]) - 1) < 0.1


def test_local_ladder(tmp_path):
    if "libx264 " not in subprocess.check_output(
        ["ffmpeg", "-hide_banner", "-encoders"], text=True
    ):
        pytest.skip("no x264")
    ladder = [
        "-f",
        "lavfi",
        "-i",
        "testsrc2=s=160x96:r=25:d=3",
        "-f",
        "lavfi",
        "-i",
        "sine=d=3",
        "-filter_complex",
        "[0:v]split[h][x];[x]scale=80:48[l]",
        "-map",
        "[h]",
        "-map",
        "[l]",
        "-map",
        "1:a",
        "-c:v",
        "libx264",
        "-g",
        "50",
        "-sc_threshold",
        "0",
        "-flags",
        "+cgop",
        "-b:v:0",
        "200k",
        "-b:v:1",
        "100k",
        "-c:a",
        "aac",
        "-b:a",
        "96k",
    ]
    encode(
        *ladder,
        "-f",
        "hls",
        "-hls_time",
        "2",
        "-hls_playlist_type",
        "vod",
        "-hls_flags",
        "independent_segments",
        "-master_pl_name",
        "master.m3u8",
        "-var_stream_map",
        "v:0,agroup:aud v:1,agroup:aud a:0,agroup:aud,default:yes",
        "-hls_segment_filename",
        tmp_path / "r%v_%03d.ts",
        tmp_path / "r%v.m3u8",
    )
    import re
    import xml.etree.ElementTree as ET

    def local(name):
        from pathlib import Path

        assert Path(name).name == name
        path = (tmp_path / name).resolve(strict=True)
        assert path.parent == tmp_path.resolve()
        return path

    def check_start(path, pts):
        frames = probe(
            path, "-show_frames", "-select_streams", "v:0", "-show_entries", "frame=pts,key_frame"
        )["frames"]
        assert frames[0]["key_frame"] == 1 and frames[0]["pts"] == pts

    master = (tmp_path / "master.m3u8").read_text()
    group = re.search(r'#EXT-X-MEDIA:TYPE=AUDIO,.*GROUP-ID="([^"]+)".*URI="([^"]+)"', master)
    assert group and group[2] == "r2.m3u8"
    assert re.findall(r'#EXT-X-STREAM-INF:.*AUDIO="([^"]+)"[^\n]*\n(.*)', master) == [
        (group[1], "r0.m3u8"),
        (group[1], "r1.m3u8"),
    ]
    for i in range(3):
        child = tmp_path / f"r{i}.m3u8"
        assert "#EXT-X-ENDLIST" in child.read_text()
        for uri in child.read_text().splitlines():
            if uri and not uri.startswith("#"):
                local(uri)
        encode("-xerror", "-i", child, "-f", "null", "-")
    for n in range(2):
        first = [
            probe(tmp_path / f"r{i}_{n:03d}.ts", "-show_packets", "-select_streams", "v:0")[
                "packets"
            ][0]
            for i in range(2)
        ]
        for i in range(2):
            check_start(tmp_path / f"r{i}_{n:03d}.ts", first[i]["pts"])
            encode("-xerror", "-i", tmp_path / f"r{i}_{n:03d}.ts", "-f", "null", "-")
        assert all("K" in packet["flags"] for packet in first)
        assert first[0]["pts"] == first[1]["pts"]
    encode(
        *ladder,
        "-f",
        "dash",
        "-seg_duration",
        "2",
        "-adaptation_sets",
        "id=0,streams=v id=1,streams=a",
        tmp_path / "index.mpd",
    )
    mpd = ET.parse(tmp_path / "index.mpd")
    seen = []
    for group_node in mpd.findall(".//{*}AdaptationSet"):
        kind = group_node.attrib["contentType"]
        for rep in group_node.findall("{*}Representation"):
            index = rep.attrib["id"]
            seen.append((index, kind))
            template = rep.find("{*}SegmentTemplate")
            spec = template.attrib
            init = local(spec["initialization"].replace("$RepresentationID$", index))
            whole = bytearray(init.read_bytes())
            media = spec["media"].replace("$RepresentationID$", index)
            count = sum(int(t.get("r", "0")) + 1 for t in template.findall(".//{*}S"))
            assert count >= 2
            for number in range(int(spec["startNumber"]), int(spec["startNumber"]) + count):
                segment = local(media.replace("$Number%05d$", f"{number:05d}"))
                whole.extend(segment.read_bytes())
                track = tmp_path / f"assembled{index}-{number}.mp4"
                track.write_bytes(init.read_bytes() + segment.read_bytes())
                stream = probe(track, "-show_streams")["streams"][0]
                assert stream["codec_type"] == kind
                if kind == "video":
                    assert stream["width"] == int(rep.attrib["width"])
                    check_start(track, probe(track, "-show_packets")["packets"][0]["pts"])
                encode("-xerror", "-i", track, "-f", "null", "-")
            continuous = tmp_path / f"continuous{index}.mp4"
            continuous.write_bytes(whole)
            encode("-xerror", "-i", continuous, "-f", "null", "-")
    assert sorted(seen) == [("0", "video"), ("1", "video"), ("2", "audio")]


def test_progress_and_cancel(tmp_path):
    args = ["-nostats", "-stats_period", "0.1", "-progress", "pipe:1"]
    log = encode(*args, "-f", "lavfi", "-i", "testsrc2=d=0.2", "-f", "null", "-")
    assert log.splitlines()[-1] == b"progress=end"
    partial = tmp_path / "partial.mkv"
    import time

    progress = tmp_path / "progress.log"
    with (
        progress.open("wb") as sink,
        subprocess.Popen(
            [
                "ffmpeg",
                "-nostdin",
                "-v",
                "error",
                "-n",
                *args,
                "-re",
                "-f",
                "lavfi",
                "-i",
                "testsrc2=s=64x64:d=30",
                "-c:v",
                "ffv1",
                "-flush_packets",
                "1",
                "-cluster_time_limit",
                "100",
                partial,
            ],
            stdout=sink,
            stderr=subprocess.DEVNULL,
        ) as job,
    ):
        try:
            deadline = time.monotonic() + 10
            # A hard stop may discard buffered bytes. Confirm a real partial first.
            while (
                b"progress=continue" not in progress.read_bytes()
                or not partial.is_file()
                or partial.stat().st_size == 0
            ):
                assert job.poll() is None and time.monotonic() < deadline
                time.sleep(0.05)
            job.terminate()
            assert job.wait(timeout=10) != 0
        finally:
            if job.poll() is None:
                job.kill()
    assert partial.stat().st_size > 0
    assert set(tmp_path.iterdir()) == {progress, partial}
    # A graceful stop can still emit a terminal progress record.
    if b"progress=end" in progress.read_bytes():
        assert job.returncode != 0


def render_plan(tmp_path, doc, output, *args):
    import sys
    from pathlib import Path

    edl = tmp_path / "plan.json"
    edl.write_text(json.dumps(doc))
    command = [
        sys.executable,
        Path(__file__).with_name("render-edl"),
        edl,
        "--output",
        output,
        *args,
    ]
    plan = json.loads(subprocess.check_output(command))
    assert not plan["executed"]
    argv = plan["argv"]
    for item in plan["auxiliary_files"]:
        listing = tmp_path / item["path"]
        listing.write_text(item["content"])
        argv[argv.index("<generated:edit.ffconcat>")] = str(listing)
    subprocess.run(argv, capture_output=True, check=True)


def test_fade_envelope(tmp_path):
    import array
    import sys

    source = tmp_path / "tone.wav"
    encode("-f", "lavfi", "-i", "sine=440:r=48000:d=1", source)
    doc = {
        "schema_version": 1,
        "timebase": "seconds",
        "sources": [{"asset_id": "a", "source": str(source), "duration": 1}],
        "events": [
            {
                "asset_id": "a",
                "stream_refs": ["0:a:0"],
                "in": 0,
                "out": 1,
                "treatment": {"audio_fade": {"direction": "out", "duration": 0.5, "curve": "tri"}},
            }
        ],
        "output": {"mapping": ["audio"], "expected_duration": 1},
    }
    path = tmp_path / "fade.wav"
    render_plan(tmp_path, doc, path)
    samples = array.array("h", encode("-i", path, "-f", "s16le", "-"))
    if sys.byteorder == "big":
        samples.byteswap()
    assert len(samples) == 48000
    assert 0 < max(samples[-480:]) < max(samples[:480]) / 20


def test_copy_pcm_join(tmp_path):
    doc = {
        "schema_version": 1,
        "timebase": "seconds",
        "sources": [],
        "events": [],
        "output": {"mapping": ["audio"], "expected_duration": 2},
    }
    expected = b""
    for i in range(2):
        path = tmp_path / f"tone{i}.mkv"
        encode(
            "-f",
            "lavfi",
            "-i",
            f"sine={440*(i+1)}:r=48000:d=1",
            "-ac",
            "2",
            "-c:a",
            "pcm_s16le",
            path,
        )
        expected += encode("-i", path, "-f", "s16le", "-")
        report = probe(path, "-show_streams", "-show_packets")
        evidence = tmp_path / f"probe{i}.json"
        evidence.write_text(json.dumps(report))
        track = report["streams"][0]
        signature = {
            k: track[k]
            for k in ("codec_type", "codec_name", "time_base", "sample_rate", "sample_fmt")
        }
        signature.update(channel_layout="stereo", initialization="none")
        doc["sources"].append(
            {
                "asset_id": str(i),
                "source": str(path),
                "duration": 1,
                "probe_ref": str(evidence),
                "compatibility_signature": {"streams": [signature]},
            }
        )
        doc["events"].append(
            {
                "asset_id": str(i),
                "stream_refs": [f"{i}:a:0"],
                "in": 0,
                "out": 1,
                "boundary_precision": "packet",
                "boundary_ref": str(evidence),
                "keyframe_status": "not_applicable",
            }
        )
    out = tmp_path / "joined.mkv"
    render_plan(tmp_path, doc, out, "--strategy", "concat-demuxer")
    assert encode("-i", out, "-f", "s16le", "-") == expected
