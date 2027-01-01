# Change packet packaging

Probe codec, profile, extradata, time base and destination requirements. A bitstream filter changes encoded packet representation or metadata during copy. It cannot resize or apply decoded effects. Preserve the original. Inspect `ffmpeg -bsfs` and `ffmpeg -h bsf=NAME`.

For length-prefixed H.264 going into MPEG-TS, and ADTS AAC going back into MP4, these examples make the intended conversion explicit. Require both streams. Check verbose logs first because the TS and MOV/MP4 muxers can insert the relevant filters automatically.

```sh
ffmpeg -n -i input.mp4 -map 0:V:0 -map 0:a:0 -c copy -bsf:v h264_mp4toannexb transport.ts
ffmpeg -n -i transport.ts -map 0:V:0 -map 0:a:0 -c copy -bsf:a aac_adtstoasc return.mp4
```

Do not apply AAC conversion to arbitrary LATM or HEVC conversion to H.264. Compare decoded frame hashes using -f framemd5, timestamps relative to the first frame, stream counts, priming, A/V offset and end duration. Packet bytes can differ even when pictures agree.

## FFmpeg 9.1

Check `ffmpeg -h bsf=trim` separately from `ffmpeg -h filter=trim`. Packet trim defaults to stream PTS ticks. For a diagnostic packet range specify start_type=pkt_index and end_type=pkt_index explicitly. A removed reference picture can break decoding. For a precise visible cut use decoded trim/atrim with an explicit common timeline and re-encode. Check preroll and inter-frame dependencies at each join.

Inspect `ffmpeg -h bsf=side_data` and probe packet side data before any change. Identify the exact type and why the destination needs it changed. Preserve orientation, HDR signaling and skip-sample information unless a reviewed conversion accounts for them. Compare side data and decoded behavior afterward.
