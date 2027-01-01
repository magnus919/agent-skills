# Monitor a job without mixing logs and media

Keep the source read-only, reserve a new private job directory and choose an output extension that identifies the muxer. Use a process argument list. Keep progress on stdout, diagnostics on stderr and the media in its own file. Drain both pipes concurrently or send diagnostics directly to a bounded log.

```sh
ffmpeg -n -nostdin -nostats -stats_period 0.5 -progress pipe:1 -i INPUT \
  -map 0:V:0 -map '0:a:0?' -c:v libx264 -c:a aac job/partial.mp4
```

Split each record on the first equals sign. Commit the group at progress=continue or progress=end. Ignore unknown keys. Interpret out_time_us as microseconds and tolerate N/A. Only compute percentage with a reliable expected output duration. For pipes carrying media choose a dedicated progress descriptor instead.

On cancellation signal the specific child, allow trailer flush, wait for exit and record stderr and status. Keep partial output isolated even if it probes successfully. Never promote a canceled run. Require final progress, zero exit, full decode, stream checks and target-specific verification before promoting a completed file without overwrite.

## Capture

Check the permitted device and duration before sampling. Use a synthetic input until authorized. On macOS inspect `ffmpeg -hide_banner -h demuxer=avfoundation` and `ffmpeg -f avfoundation -list_devices true -i ""` locally. Enumeration can exit nonzero. Keep identifiers private. On 9.1 select with -video_device_id or -audio_device_id before -i using a listed uid: value or available serial: value. USB IDs can change after reboot. Reconfirm identity and never silently fall back to the default microphone or camera.

Check -h encoder=h264_videotoolbox or -h encoder=h264_nvenc for current options. First exercise one second of testsrc2 at the requested resolution, pixel format and cadence. Then measure the authorized capture path separately for dropped frames, device clock drift and transfer overhead. A listed encoder cannot establish driver availability.

Source: [9.1 device options](https://github.com/FFmpeg/FFmpeg/blob/n9.1/doc/indevs.texi).
