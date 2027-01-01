# Package local video on demand

Use a fresh private output directory per run. Segment muxers write many files. Never reuse a live playlist path. Check encoders and muxers, available disk space and a fixed source timeline. This example assumes 16:9 progressive square pixels at least 1280×720 and one AAC-compatible audio program. Choose sizes and bitrates from the target contract.

In Bash use the same ladder for two separate outputs. Both encoders see the same 25 fps clock and closed 50-frame GOP. Short final segments are expected.

```bash
ladder=(-n -i input.mp4 -filter_complex
  '[0:V:0]fps=25,split=2[x][y];[x]scale=1280:720[h];[y]scale=640:360[l]'
  -map '[h]' -map '[l]' -map 0:a:0 -c:v libx264 -pix_fmt yuv420p
  -g 50 -keyint_min 50 -sc_threshold 0 -flags +cgop
  -b:v:0 2500k -b:v:1 800k -c:a aac -b:a 128k -ar 48000)
ffmpeg "${ladder[@]}" -f hls -hls_time 2 -hls_playlist_type vod \
  -hls_flags independent_segments -master_pl_name master.m3u8 \
  -var_stream_map 'v:0,agroup:aud v:1,agroup:aud a:0,agroup:aud,default:yes' \
  -hls_segment_filename 'hls/r%v_%03d.ts' 'hls/r%v.m3u8'
ffmpeg "${ladder[@]}" -f dash -seg_duration 2 -use_timeline 1 -use_template 1 \
  -adaptation_sets 'id=0,streams=v id=1,streams=a' dash/index.mpd
```

Pre-create empty hls and dash directories. Verify each URI resolves inside its package. Reject external destinations and traversal. Inspect audio group links, codecs, bandwidth, durations and end markers. Decode every HLS child playlist locally with -xerror and map each rendition explicitly for DASH when the demuxer is available. Otherwise inspect initialization plus matching fragments offline and record the missing demuxer. Compare first keyframe times per rendition across all segments, allowing only the declared time-base tolerance. Decode each segment in a fresh process with its own initialization data and check the first displayed frame. A manifest flag by itself proves nothing about random access. Verify switches in the actual target player before claiming seamless adaptation. No serving or publishing is required.
