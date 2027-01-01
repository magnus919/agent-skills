# Check orientation, geometry and color

Probe streams and a bounded set of decoded frames. Record coded dimensions, sample aspect ratio (SAR), display aspect ratio (DAR), display matrix, field order, bit depth, range, primaries, transfer, matrix and HDR side data. Missing tags require provenance or a known reference. Preserve an untouched master.

* DAR before rotation is width × SAR / height. A 720×576 picture with SAR 16:15 displays as 4:3. Use scale=768:576,setsar=1 for square pixels in this case. Setting SAR alone changes the intended shape.
* FFmpeg normally autorotates while transcoding. Check the decoded orientation before adding transpose. If taking manual control use -noautorotate before -i and handle the display matrix explicitly. Check output pixels and player rotation for a double turn.
* Confirm interlace across moving samples with idet and field-order evidence. For confirmed interlace consider bwdif=mode=send_field:parity=auto:deint=all, then account for doubled cadence. Check for telecine separately.

## HDR derivative

Changing color tags alone leaves sample values unchanged. For confirmed limited-range BT.2020 nonconstant-luminance PQ input, this example assumes valid input tags, a verified 1,000-nit source peak and a 100-nit nominal reference (peak=10 in linear reference units) and a compatible audio stream. Check zscale, tonemap and libx264 first. Stop if the transfer or source peak is uncertain. HLG and dynamic metadata need separate decisions.

```sh
ffmpeg -n -i hdr.mkv -map 0:V:0 -map '0:a:0?' \
 -vf 'zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=mobius:peak=10:desat=2,zscale=t=bt709:m=bt709:r=limited:dither=error_diffusion,format=yuv420p' \
 -c:v libx264 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -c:a copy sdr.mkv
```

Check the decoded output for stale HDR metadata, verify tags and compare shadows, neutral patches, saturated objects and highlight detail against a known ramp. Look for clipping and banding on the target display. A synthetic ramp only checks the exercised stages.

## Still and animated inputs

On 9.1 inspect `ffmpeg -h filter=gainmap` and the local JPEG multi-picture demuxer and muxer listings. Identify base image, auxiliary images and metadata before extracting a flattened preview. Compare base and enhanced rendering in a capable viewer. For animated WebP on 9.x use -show_frames and -count_frames to check timing, alpha and frame count. Inspect transparency over contrasting backgrounds and verify looping in the destination.
