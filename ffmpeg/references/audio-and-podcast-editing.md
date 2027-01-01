# Audio and Podcast Editing

Separate mechanical assembly, signal processing, and editorial judgment. FFmpeg can measure and transform audio; it cannot decide whether a pause, breath, correction, tone, identity, or statement should be removed.

## Intake and plan

Probe each candidate stream and record codec, sample format/rate, channel count/layout, time base, start/duration, disposition, and language metadata. Define the output contract, target loudness policy if one exists, required channel layout, allowed repairs, prohibited edits, and review owner.

Divide proposed work into:

- **Mechanical:** explicit range cuts, reorder, fades, slate/tone removal, channel mapping, resampling, and encoding.
- **Signal repair:** gain, equalization, hum/noise reduction, de-essing, dynamics, clipping prevention, or dropout repair.
- **Editorial:** removing speech, changing sequence, shortening pauses, selecting takes, or altering context.

Put source ranges and evidence in a podcast edit plan or EDL. A transcript is a navigation aid; verify words, timing, speaker changes, and context by listening to the source.

## Measurement and candidate detection

Relevant filters include:

- `astats` for time-domain audio statistics;
- `volumedetect` for volume statistics;
- `ebur128` for EBU R128 analysis and metadata/log output;
- `loudnorm` for EBU R128 normalization and measured values;
- `silencedetect` for threshold- and duration-based silence candidates;
- `aphasemeter` for channel phase measurements where applicable.

Record the exact interval, filter options, channel mode, FFmpeg build, and unfiltered source. Noise floors, breaths, room tone, music, cross-talk, and codec artifacts can invalidate a generic threshold.

`scripts/audio-inspect` implements a bounded evidence path. Select `--measure-silence`, `--measure-loudness`, and/or `--measure-clipping`; each requested measurement records the command, analysis window, filter, thresholds, and local build. A missing filter produces `UNAVAILABLE`, not a fabricated value. Silence intervals and peak-based clipping flags are candidates with a listening-review gate.

Pass `--transcript` only a timed JSON document with a non-empty `quality` object and `segments` containing `start`, `end`, and `text`. The report retains timing and a text digest rather than reproducing transcript content. A supplied `proposed_action` remains `needs_listening_review`. Output codec/rate/layout and loudness limits form a declared contract; handles and fades are plan fields, not executed edits. `--report-output` creates a new file exclusively and refuses overwrite.

For loudness normalization, a measured first pass followed by a parameterized second pass is more reviewable than assuming one-pass behavior meets a delivery policy. Verify the rendered output again; a filter’s reported target is not acceptance evidence by itself.

## Editing and processing

- Use `atrim` for ranges and `asetpts=PTS-STARTPTS` when a segment needs a zero-based timeline.
- Use the concat filter after making sample rate, sample format, and channel layout deliberate.
- Use `afade`/`acrossfade` only when their duration and overlap are editorially approved.
- Treat `silenceremove` as an editorial transform, not harmless cleanup.
- Apply `highpass`, `lowpass`, `afftdn`, `arnndn`, compression, limiting, or normalization only after a bounded comparison. Filter availability and behavior depend on the local build and options.
- Avoid repeated lossy encoding. Keep a suitable intermediate when multiple review passes are required.
- Map audio and attached video/subtitle streams explicitly; define metadata and chapter retention.

## Listening acceptance

Listen to the opening and closing, every cut/fade/transition, all repaired regions, representative loud and quiet passages, channel fold-down if relevant, and any section flagged by measurements. Check speech intelligibility, clicks, truncation, pumping, tonal shifts, room-tone jumps, phase issues, context, and sync with video. Test the intended destination.

Keep review records privacy-safe: use opaque speaker labels, quote only the minimum required text, and do not publish raw transcripts, private paths, or embedded tags.

## Evidence and heuristic boundary

| Classification | Boundary |
|---|---|
| Direct evidence | Probe fields, decoded samples, filter measurements, commands, logs, and attributed listening observations for declared intervals. |
| Threshold evidence | Silence, loudness, clipping, or phase candidates under explicitly recorded filter settings. |
| Heuristic | Speaker labels, transcript timing, “noise-only” regions, acceptable pause length, or a preset suitable for another recording. |
| Editorial judgment | Whether an edit preserves meaning, consent, tone, and continuity. This requires accountable listening review. |
| Not established | Whole-program quality from a few measurements, speaker identity, legal clearance, accessibility, or destination acceptance from an FFmpeg exit status. |

## Official FFmpeg sources

- [ffprobe Documentation](https://ffmpeg.org/ffprobe.html) — audio stream and packet/frame inspection.
- [ffmpeg Documentation](https://ffmpeg.org/ffmpeg.html) — mapping, filtering, codecs, timestamps, and transcoding.
- [FFmpeg Filters Documentation](https://ffmpeg.org/ffmpeg-filters.html) — `atrim`, `asetpts`, concat, fades, silence, statistics, loudness, equalization, denoising, dynamics, and resampling filters.
- [FFmpeg Resampler Documentation](https://ffmpeg.org/ffmpeg-resampler.html) — resampling and rematrixing options.
- [FFmpeg Codecs Documentation](https://ffmpeg.org/ffmpeg-codecs.html) — codec-specific capabilities and options.

Official documentation establishes mechanics, not local component availability, editorial correctness, or compliance with an external delivery specification.

Silence intervals use window-relative start and end in seconds. Match source_start and source_end to source-relative transcripts. Check alignment by listening before cutting. An open_ended interval stops at the analysis boundary, which may precede the actual end of silence.

## Two-pass delivery loudness

Use the requested integrated loudness, range and true-peak ceiling. This example assumes a complete stereo program, -16 LUFS, 11 LU and -1.5 dBTP. Measure the final mix after cuts, channel mapping and processing. Keep those steps identical on both passes.

```sh
ffmpeg -nostats -i mix.wav -map 0:a:0 -af loudnorm=I=-16:LRA=11:TP=-1.5:print_format=json -f null -
```

Read the final JSON on stderr. Reject missing, nonfinite or out-of-range values, including gated silence. Bind I0, R0, P0, T0 and O0 to validated input_i, input_lra, input_tp, input_thresh and target_offset respectively.

```sh
ffmpeg -n -nostats -i mix.wav -map 0:a:0 \
 -af "loudnorm=I=-16:LRA=11:TP=-1.5:measured_I=$I0:measured_LRA=$R0:measured_TP=$P0:measured_thresh=$T0:offset=$O0:linear=true:print_format=json" \
 -ar 48000 -c:a aac -b:a 160k delivery.m4a &&
ffmpeg -nostats -i delivery.m4a -map 0:a:0 -af ebur128=peak=true -f null -
```

Read normalization_type on pass two. Linear gain may fall back to dynamic processing if source range exceeds the target or gain breaches the ceiling. If dynamics must stay intact, stop and renegotiate. For mono intended for stereo playback, choose dual_mono=true on both loudnorm passes and dualmono=true for ebur128 verification. Keep native mono measurement for mono playback. Check decoded integrated LUFS within the agreed tolerance and true peak against the ceiling. The summary rounds peaks to tenths. A displayed -1.5 dBTP cannot establish compliance at a -1.5 ceiling. Require headroom beyond rounding uncertainty or verify with a higher precision meter and keep borderline readings unresolved. AAC can overshoot. Lower the requested peak and repeat from the mix if necessary. Listen for pumping and compare the quietest speech.
