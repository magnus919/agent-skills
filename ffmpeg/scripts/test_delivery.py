"""Short synthetic checks for documented commands."""
import json
import shutil
import subprocess

import pytest

pytestmark = pytest.mark.skipif(
    not all(shutil.which(name) for name in ("ffmpeg", "ffprobe")), reason="needs FFmpeg tools"
)


def encode(*args):
    return subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-n", *args],
                          capture_output=True, check=True).stdout


def probe(path, *args):
    return json.loads(subprocess.check_output(
        ["ffprobe", "-v", "error", "-of", "json", *args, path]))


@pytest.mark.parametrize("rate", [44100, 48000])
def test_delivery_rate(rate):
    pcm = encode("-f", "lavfi", "-i", f"sine=r={rate}:d=1", "-af",
                 "aformat=sample_rates=48000", "-f", "s16le", "-")
    assert len(pcm) == 48000 * 2


def test_video_without_sound():
    encode("-xerror", "-f", "lavfi", "-i", "testsrc2=d=0.2",
           "-map", "0:V?", "-map", "0:a?", "-f", "null", "-")


def test_vfr_clock(tmp_path):
    def times(mode):
        path = tmp_path / (mode + ".mkv")
        encode("-f", "lavfi", "-i", "testsrc2=s=64x64:r=10:d=1",
               "-vf", "select='not(eq(n,4))'", "-fps_mode", mode, "-c:v", "ffv1", path)
        frames = probe(path, "-show_frames", "-show_entries", "frame=best_effort_timestamp_time")
        return [round(float(f["best_effort_timestamp_time"]) * 10) for f in frames["frames"]]

    assert times("passthrough") == [0, 1, 2, 3, 5, 6, 7, 8, 9]
    assert times("cfr") == list(range(10))
