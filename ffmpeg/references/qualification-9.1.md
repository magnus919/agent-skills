# FFmpeg 9.1 migration and verification

## Upgrade existing plans

* Map one exact input:type:ordinal per requested stream. Use V to skip attached pictures. A copy join requires consistent track ordinals. Keep requested tracks mandatory.
* Replace audio_fade=true with a direction, duration in seconds and curve as in the EDL template. Omit it for an unchanged envelope. Fades require decoding.
* For copy joins replace shorthand signatures with ordered descriptors and probe_ref per source, plus boundary_ref per event. Use the copy migration section of the EDL guide. Retain exact rational rates. Omit transformation settings on copy.
* Silence interval start and end remain relative to the window. Use source_start and source_end against a source transcript.
* Specify -fps_mode per output video stream. Preserve intentional offsets when moving from independent timestamp resets to a common edit timeline.

## Reproduction record

On 2027-01-01 on macOS, run `python3 -B -m pytest --no-cov -q ffmpeg/scripts` from the catalog root with each binary pair first on PATH. Run `ffmpeg -version` and `ffprobe -version` to check both. Fixtures are synthetic. The suite includes fake inventory and plan tests as well as actual renders.

| Runtime | Observed result | Scope |
| --- | --- | --- |
| Homebrew 9.0.1 | 68 passed | Includes x264, AAC, PCM, FFV1, local HLS playlists and reconstructed DASH tracks |
| [9.1 source](https://github.com/FFmpeg/FFmpeg/tree/74e4393595cf2b5857f0da925c4e0dd74ea306e5) | 68 passed | macOS CPU build with zlib and x264, network disabled |
| 8.1.2 | Historical inventory fixture | No new runtime qualification |

The 9.1 build used `--disable-doc --disable-debug --disable-ffplay --disable-network --disable-autodetect --disable-optimizations --enable-gpl --enable-libx264 --enable-zlib`. Without zlib the minimal build lacked PNG encoding and four fixture workflows failed. Check required encoders before rendering. Use -bsfs for packet trim and side_data, -filters for gainmap and -h demuxer=avfoundation for device options. See the [tagged changes](https://github.com/FFmpeg/FFmpeg/blob/n9.1/Changelog).

Output tests measure the selected tone, fade envelope, sample-exact PCM join, VFR timeline, remuxed picture hash, file size, decoded AAC loudness, linear ramp and HLS segment starts. They also exercise job interruption. Test results do not certify target players, physical devices, GPU paths, HDR display appearance, full zscale conversion, optional VMAF, or model behavior. Require separate evidence for those claims.
