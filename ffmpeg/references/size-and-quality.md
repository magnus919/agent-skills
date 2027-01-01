# Choose an encoding budget

Ask for the exact byte limit, duration, tracks, codec constraints and playback devices. For predictable visual quality start with a representative crop-free sample and libx264 CRF 20 at medium. Lower CRF usually increases quality and bytes. Presets trade CPU for compression. Add -maxrate and -bufsize for a decoder buffer contract. Neither CRF nor a peak ceiling guarantees a file size.

For a strict upload limit, use floor(8 × (limit_bytes − reserve_bytes) / duration_seconds − sum_audio_bits_per_second). Reserve muxing and other streams explicitly. For 60 seconds, 10,000,000 bytes, 200,000 reserved and 128,000 bit/s audio, budget 1,178,666 bit/s for video. Round down. If the remainder is unusable, negotiate duration, resolution or tracks. Never truncate with -fs to claim a complete file.

Use a unique empty private directory per job for pass logs. Both passes need identical video selection, frame range, filters, rate and encoder settings. This POSIX example assumes one required audio stream.

```sh
ffmpeg -n -i INPUT -map 0:V:0 -an -c:v libx264 -b:v 1178k -preset medium \
  -pass 1 -passlogfile "$JOB/video" -f null -
ffmpeg -n -i INPUT -map 0:V:0 -map 0:a:0 -c:v libx264 -b:v 1178k -preset medium \
  -pass 2 -passlogfile "$JOB/video" -c:a aac -b:a 128k output.mp4
ffprobe -v error -show_entries format=size,duration -show_streams -of json output.mp4
```

If oversized, reduce bitrate using observed overhead and rerun both passes in a fresh directory. Verify exact bytes, duration, audio endpoints and target playback. Log actual dimensions, color interpretation and decoded frame count. Only compare matching frames with identical geometry, cadence, range and transfer. Reject unequal lengths before this diagnostic.

```sh
ffmpeg -i output.mp4 -i INPUT -filter_complex \
 '[0:V:0]settb=AVTB,setpts=PTS-STARTPTS[d];[1:V:0]settb=AVTB,setpts=PTS-STARTPTS[r];[d][r]ssim=shortest=1[q]' \
 -map '[q]' -an -f null -
```

For optional libvmaf check build, model version and viewing assumptions. Keep distorted input first. Compare scores only under the same conditions. Inspect worst frames, motion, fine text and dark gradients at delivery size.
