# Command Cookbook

These are learning commands, not universal production defaults. Check the installed build, input streams, target requirements, and output with `ffprobe`.

## Inspect

```sh
ffprobe -v error -show_format -show_streams -of json input.mp4
```

## List local capabilities

```sh
ffmpeg -hide_banner -formats
ffmpeg -hide_banner -codecs
ffmpeg -hide_banner -filters
ffmpeg -hide_banner -encoders
ffmpeg -hide_banner -hwaccels
```

## Remux without re-encoding

```sh
ffmpeg -n -i input.mkv -map 0 -c copy output.mp4
```

## Explicit transcode

```sh
ffmpeg -n -i input.mov -map 0:v:0 -map 0:a:0 \
  -c:v libx264 -crf 20 -preset medium \
  -c:a aac -b:a 160k output.mp4
```

## Scale and resample

These examples assume the first ordinary video and, where present, the first audio have been confirmed as the desired program. Check languages, dispositions and playback. If commentary comes first, substitute the intended ordinal. Remove the question mark when audio is required.

```sh
ffmpeg -n -i input.mp4 -map 0:V:0 -map '0:a:0?' -vf 'scale=1280:-2' -ar 48000 output.mp4
```

## Overlay a second input

```sh
ffmpeg -n -i video.mp4 -i logo.png \
  -filter_complex '[0:v][1:v]overlay=20:20[v]' \
  -map '[v]' -map 0:a:0 -c:v libx264 -c:a copy output.mp4
```

## Fast exploratory cut

For video with optional first audio, confirm the intended tracks before selecting them. For an audio-only MP4, omit the video map and require the selected audio. These two examples assume track zero is wanted. Substitute the actual ordinal or add maps for other tracks.

```sh
ffmpeg -n -ss 00:01:00 -i audio.mp4 -map 0:a:0 -t 00:00:20 -c copy excerpt.m4a
ffmpeg -n -ss 00:01:00 -i input.mp4 -map 0:V:0 -map '0:a:0?' -t 00:00:20 -c copy cut.mp4
```

## Extract audio

```sh
ffmpeg -n -i input.mp4 -map 0:a:0 -vn -c:a flac output.flac
```

## Generate a synthetic test asset

```sh
ffmpeg -n -f lavfi -i 'testsrc2=size=320x180:rate=30' \
  -f lavfi -i 'sine=frequency=440:sample_rate=48000' \
  -map 0:v:0 -map 1:a:0 -t 2 -c:v libx264 -pix_fmt yuv420p -c:a aac test.mp4
```

The scale and cut recipes select one non-artwork video and optional first audio. They discard alternate tracks and subtitles. The overlay and transcode examples require audio. Probe required streams before decoding. Use -map 0 only if every stream fits the destination.

## Diagnostic null output

Confirm at least one ordinary video or audio stream exists before running this diagnostic. Stop on artwork-only input. Decode all ordinary video and audio streams, including secondary tracks. Inspect artwork, captions, chapters and attachments separately. A missing required track must fail the probe contract even if optional maps succeed.

```sh
ffmpeg -nostdin -v error -xerror -i input.mp4 -map '0:V?' -map '0:a?' -f null -
```

## Build-aware filter check

```sh
ffmpeg -filters | grep -E 'scale|fps|drawtext|subtitles'
ffmpeg -h filter=scale
```

SOURCES (LAYER 3 NAVIGATION)
https://ffmpeg.org/ffmpeg.html
 -> Primary command syntax, mapping, copy/transcode, seeking, and filtering options.

https://ffmpeg.org/ffprobe.html
 -> Primary inspection and machine-readable output.

references/local-verification.md
 -> Commands actually exercised on the local FFmpeg 8.1.2 build.
