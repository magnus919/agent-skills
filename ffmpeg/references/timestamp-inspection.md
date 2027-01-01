# Locate the first wrong frame

Ask which timeline the target refers to. Record format start, individual stream starts, time bases and any edit list. For a reported glitch at 12 seconds in a zero-based source, start earlier to include decoder preroll.

```sh
ffprobe -v error -select_streams V:0 -read_intervals '10%+4' -show_packets \
  -show_entries packet=pts_time,dts_time,duration_time,flags,pos -of json INPUT
ffprobe -v error -select_streams V:0 -read_intervals '10%+4' -show_frames \
  -show_entries frame=best_effort_timestamp_time,duration_time,key_frame,pict_type -of json INPUT
ffprobe -v error -select_streams a:0 -read_intervals '10%+4' -show_packets \
  -show_entries packet=pts_time,duration_time:packet_side_data=side_data_type,skip_samples,discard_padding -of json INPUT
```

Interval seeking can land before the requested start. Relative duration starts at the actual seek point. Check coverage, expand within the sampling budget or record an unresolved boundary. Missing timestamps are unknown. Compare DTS in decode order and PTS in presentation order. B-frame reordering can make packet PTS nonmonotonic. A K flag locates a candidate access point. Decode through it and check the first intended picture, last picture before the join and first after it. Inspect audio priming and audible gaps separately.

Compute differences between successive displayed times. Compare in stream ticks, allowing rounding. Unequal average and nominal rates alone cannot prove VFR. For example 0, 40, 80, 160 ms contains an 80 ms gap. Inspect content and the source before deciding whether to fill it.

```sh
ffmpeg -n -i INPUT -map 0:V:0 -map '0:a:0?' -c:v libx264 -enc_time_base:v demux -fps_mode:v passthrough -c:a copy retain.mkv
ffmpeg -n -i INPUT -map 0:V:0 -map '0:a:0?' -vf fps=25 -fps_mode:v cfr -c:v libx264 -c:a copy fixed.mkv
```

On FFmpeg 9, demux requests the source time base for the encoder. Check encoder support and compare actual ticks after muxing. Use compatible streams and a muxer with enough timestamp precision. Repeat the probes on each output. Compare gaps, frame count, visible endpoints, total duration and audio offset against the requested policy. For exact cut work, decode and trim when packet boundaries disagree with the intended content.
