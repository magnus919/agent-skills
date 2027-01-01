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
