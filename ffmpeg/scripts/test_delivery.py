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


def test_alternate_audio(tmp_path):
    source = tmp_path / "dual.mkv"
    encode("-f", "lavfi", "-i", "sine=440:d=1", "-f", "lavfi", "-i", "sine=880:d=1",
           "-map", "0:a", "-map", "1:a", "-c:a", "aac", "-metadata:s:a:0", "language=eng",
           "-metadata:s:a:1", "language=spa", source)
    output = tmp_path / "dual.mp4"
    encode("-i", source, "-map", "0:a:1", "-map", "0:a:0", "-c", "copy",
           "-disposition:a:0", "default", "-disposition:a:1", "0", output)
    tracks = probe(output, "-show_streams")["streams"]
    assert [(s["tags"]["language"], s["disposition"]["default"]) for s in tracks] == [
        ("spa", 1), ("eng", 0)]


def test_two_pass(tmp_path):
    if "libx264 " not in subprocess.check_output(["ffmpeg", "-hide_banner", "-encoders"], text=True):
        pytest.skip("no x264")
    output = tmp_path / "small.mp4"
    common = ["-f", "lavfi", "-i", "testsrc2=s=160x120:d=2:r=25", "-map", "0:V:0",
              "-c:v", "libx264", "-b:v", "120k", "-passlogfile", tmp_path / "private"]
    encode(*common, "-pass", "1", "-f", "null", "-")
    encode(*common, "-pass", "2", output)
    assert output.stat().st_size <= 50000
    assert float(probe(output, "-show_format")["format"]["duration"]) == 2
    encode("-i", output, *common[:4], "-filter_complex",
           "[0:v][1:v]ssim=shortest=1[q]", "-map", "[q]", "-f", "null", "-")


def test_display_geometry(tmp_path):
    path = tmp_path / "portrait.mkv"
    encode("-f", "lavfi", "-i", "testsrc2=s=720x576:d=0.1", "-vf",
           "setsar=16/15,scale=768:576,setsar=1,transpose=clock", "-c:v", "ffv1", path)
    stream = probe(path, "-show_streams")["streams"][0]
    assert (stream["width"], stream["height"], stream["sample_aspect_ratio"]) == (576, 768, "1:1")


def test_linear_ramp():
    import array

    plane = array.array("f", [0.0, 0.25, 1.0, 4.0] * 4)
    result = subprocess.run(
        ["ffmpeg", "-v", "error", "-f", "rawvideo", "-s", "4x4", "-pix_fmt", "gbrpf32le",
         "-i", "-", "-vf", "tonemap=tonemap=mobius:peak=4:desat=0", "-f", "rawvideo", "-"],
        input=plane.tobytes() * 3, capture_output=True, check=True)
    a, b, c, d = array.array("f", result.stdout)[:4]
    assert a < b < c < d <= 1.001
