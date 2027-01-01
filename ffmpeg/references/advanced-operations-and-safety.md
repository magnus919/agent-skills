# Advanced Operations and Safety

## Hardware acceleration is a pipeline decision

Hardware acceleration may affect decoding, filtering, and encoding separately. A hardware encoder alone does not guarantee faster end-to-end processing. Transfers between system memory and device memory can erase gains, and hardware encoders can have different quality, feature, and rate-control behavior from software encoders.

First inspect the local build:

```sh
ffmpeg -hwaccels
ffmpeg -encoders
ffmpeg -filters | grep -E 'cuda|vaapi|qsv|videotoolbox|vulkan'
```

The recorded local macOS build (see `local-verification.md`) lists `videotoolbox`. NVIDIA CUDA examples from the vendor guide do not transfer to other platforms. Verify the exact device, pixel formats, filter path, and encoder on the target build before benchmarking.

## Timestamp and synchronization diagnosis

When audio drifts, video freezes, concat jumps, or duration is wrong, collect:

```sh
ffprobe -v error -show_streams -show_format -of json input
ffmpeg -loglevel verbose -i input -f null -
```

Compare stream start times, durations, time bases, frame rates, sample rates, packet ordering, and whether a muxer is buffering sparse streams. Avoid cargo-culting timestamp flags. Options such as `-start_at_zero`, `-copyts`, per-output-stream `-fps_mode`, `setpts`, `asetpts`, `aresample`, and `avoid_negative_ts` solve different problems and can interact.

### Audio drift: diagnose before adjusting

Match visible and audible events near the beginning, middle and end. Record signed audio-minus-video offsets. A constant +120 ms suggests a fixed delay. Growth from zero to +120 ms over 600 s suggests a 200 ppm rate error. A step at a splice suggests discontinuity. Check edit lists and priming before shifting audio.

Correctly labeled 44.1 and 48 kHz tracks can stay synchronized. Use `aformat=sample_rates=48000` or `aresample=48000` for a delivery rate. Resampling alone preserves elapsed time. Check source clock labels before correcting a slope. `aresample=async=1` fills or trims against audio timestamps. Values above 1 bound stretch or squeeze in samples per second. This filter cannot inspect the video clock. `first_pts=0` can pad or trim the opening.

Preserve intentional delay with a common timeline and explicit padding when needed. Stop before using render-edl for offset streams until aligned copies preserve that delay. Independent STARTPTS resets may erase it. Recheck all three events after export. Use `-fps_mode:v passthrough` to retain timestamps where supported, vfr to avoid duplicate timestamps, or cfr with a requested rate to duplicate or drop frames. FFmpeg 9 removed the global vsync option.

If drift appears only in a specific player or receiver, verify the container edit lists and stream timestamps there before changing the encode; the muxer may be preserving an offset the encoder did not create.

## Reproducible experiments

Pin the binary version, record `ffmpeg -version` and `-buildconf`, preserve the exact input or synthetic generator, and probe both sides. Run more than once when measuring speed. Separate wall-clock throughput from output quality and compatibility. If a tutorial omits hardware, build, driver, codec settings, or measurement method, treat its performance claim as incomplete.

## Security and operational boundaries

Do not feed untrusted media to an experimental decoder or enable permissive protocol behavior without understanding the exposure. Avoid secrets in command-line arguments when process listings or logs can expose them. Restrict network protocols and destinations. Refuse overwrites by default during development, write to a new path, and keep the original until the output is independently verified.

A syntax check, successful process exit, valid container, or local playback test proves only that layer. Acceptance should match the real boundary: target player, editor, streaming receiver, archival standard, or API consumer.

## Advanced learning resources

Use the official filter, codec, format, protocol, utility, scaler, and resampler manuals as the reference corpus. Use `slhck/ffmpeg-encoding-course` for a structured intermediate bridge, `amiaopensource/ffmprovisr` for preservation-oriented practice, and the NVIDIA guide for a vendor-specific hardware path. The official Trac wiki is useful but was inaccessible during this research pass, so its examples remain leads rather than verified evidence.

SOURCES (LAYER 3 NAVIGATION)
https://ffmpeg.org/ffmpeg-codecs.html
 -> Codec options, rate control, time bases, error detection, and encoder-specific behavior.

https://ffmpeg.org/ffmpeg-protocols.html
 -> Protocol options, network I/O, timeouts, and whitelists.

https://ffmpeg.org/ffmpeg-formats.html
 -> Probing, interleaving, timestamp shifting, and muxer/demuxer behavior.

https://ffmpeg.org/ffmpeg-resampler.html
 -> Sample-rate conversion, compensation, and the async/first_pts options used for audio drift repair.

https://ffmpeg.org/ffmpeg-filters.html
 -> setpts/asetpts, aformat, and timestamp normalization filters.

https://docs.nvidia.com/video-technologies/video-codec-sdk/13.0/ffmpeg-with-nvidia-gpu/index.html
 -> NVIDIA-specific CUDA/NVENC pipeline examples and performance cautions.

https://github.com/slhck/ffmpeg-encoding-course
 -> Maintained secondary course for encoding concepts and practical progression.

https://github.com/amiaopensource/ffmprovisr
 -> Secondary preservation/media workflow recipe collection.

https://ffmpeg.org/download.html
 -> Official release and source-build guidance.
