# FFmpeg skill assessment against FFmpeg 9.1

1 January 2027 · catalog 51be758e · last change under ffmpeg/ addad860 (also the latest path commit on GitHub at review time)

**Fix silent changes to editorial intent first.** The skill already teaches inspection, source preservation, bounded visual evidence and downstream acceptance unusually well. Its 11 helpers, 18 references and 15 eval cases lean toward editorial review. A user asking for a smaller file, intact alternate tracks or a sync repair gets considerably less practical help. Priorities below reflect consequence and breadth of application. No traffic or query analytics were used.

## Evidence boundary

The [release page](https://ffmpeg.org/download.html) lists 9.1 (20 November 2026) as the latest stable series. The later 9.0.3 and 8.1.4 dates are maintenance releases. Compare the [tagged changelog](https://github.com/FFmpeg/FFmpeg/blob/n9.1/Changelog) and source at n9.1 (74e4393595cf2b5857f0da925c4e0dd74ea306e5). The skill labels its local 8.1.2 notes as historical. Keep those results intact.

Execution here used Homebrew FFmpeg 9.0.1 and Python 3.13.6. No 9.1 runtime, GPU, live receiver or player qualification. No model evals were run. The two Python test modules produced 47 passes and one failure. The repository-wide coverage gate also failed because this scoped run did not cover the central scripts package. Reproduce the helper tests alone with `python3 -m pytest --no-cov -q ffmpeg/scripts`.

## Remediation queue

### 1. Prevent plausible but wrong edits

* **Wrong track, reproduced.** In a private copy of ffmpeg/templates/edit-decision-list.json change 0:a:0 to 0:a:1. Run `python3 ffmpeg/scripts/render-edl edit.json --output review.mkv`. The plan succeeds and emits [0:a:0]. In scripts/render-edl lines 117–127 and 212 the checks cover the input prefix and media marker. Lines 292–296 hard-code the first track. The copy path at 395–397 also selects first tracks and makes them optional. A dub or commentary selection can silently change. Parse and honor exact selections or reject unsupported ones. Require requested streams. Test with two distinguishable audio tones, verify the rendered tone and reject missing tracks. Include attached artwork before real video and distinguish v from V.
* **Dropped treatment, reproduced.** Run the same planner on the unchanged template. It requests audio_fade=true. The graph has no fade and the planner gives no unsupported-treatment error. It does reject transitions. Specify fade duration, direction and curve before implementing, or reject unresolved fades. Test both decoded and copy plans. A copy plan cannot apply a decoded audio fade.
* **Weak copy evidence, code review.** Lines 329–358 accept any equal nonempty signature dictionaries. The template omits time bases and rounds 30000/1001 to 29.97 in the output. A signature match alone cannot support the planner’s claim about probed sources. Require ordered stream descriptors with exact time bases, codec parameters and relevant initialization data, plus a probe reference. Separate caller assertions from verified boundaries. Reject contradictory output transformations on copy. Test equal labels with different time bases and non-keyframe preroll. See the [concat demuxer](https://github.com/FFmpeg/FFmpeg/blob/n9.1/doc/demuxers.texi).
* **Ambiguous silence positions, reproduced.** Generate five seconds with `ffmpeg -n -f lavfi -i anullsrc=r=8000:cl=mono:d=5 silence.wav`. Run `python3 ffmpeg/scripts/audio-inspect silence.wav --analysis-start 2 --analysis-duration 1 --measure-silence --json`. The window is 2–3 s and the interval is 0–1 s. The report includes the window but leaves interval coordinates implicit. Lines 108–131 use raw times while 340–344 supply a source-based fallback end for unmatched starts. Define both window and source coordinates, clamp to available duration, and test a partial final window and open silence. Keep transcript comparisons on the same timeline.

### 2. Correct the technical guidance and tests

* **Audio drift.** In references/advanced-operations-and-safety.md lines 26–34, replace the claim that differing sample rates cause drift. Correctly timed 44.1 and 48 kHz streams can remain synchronized. Measure offset at multiple points, distinguish fixed delay, clock slope and discontinuities, then choose a correction. The resampler follows audio timestamps. It has no direct video clock input. async=1 enables filling/trimming, values above 1 bound stretch/squeeze in samples per second. first_pts=0 may pad or trim a deliberate offset. Independently zeroing both streams can also erase an intended delay. Test a delayed clap and a known rate error separately. See [resampler options](https://github.com/FFmpeg/FFmpeg/blob/n9.1/doc/resampler.texi).
* **Option names.** Local `ffmpeg -vsync 0 -version` fails. The [9.1 option table](https://github.com/FFmpeg/FFmpeg/blob/n9.1/fftools/ffmpeg_opt.c#L1925) exposes per-output-stream -fps_mode. Teach passthrough, vfr and cfr with a VFR fixture and compare frame timestamps. The same reference suggests singular sample_rate for aformat. Local `ffmpeg -v error -f lavfi -i sine=d=1 -af aformat=sample_rate=48000 -f null -` fails. Use aformat=sample_rates=48000 or aresample=48000. See [aformat](https://github.com/FFmpeg/FFmpeg/blob/n9.1/doc/filters.texi#L1965).
* **Broken test invocation.** scripts/test_media_workflows.py lines 565–566 pass --silence-threshold and -50dB separately. argparse rejects the second token before FFmpeg starts. The README already uses the working equals form. Re-running the failed test with just `--silence-threshold=-50dB` substituted in memory passed. Keep that regression independent of FFmpeg version.
* **Cookbook consistency.** The scale, quick cut and diagnostic examples rely on automatic selection. The synthetic example lacks -n and explicit maps. Label intentionally selective examples, show required vs optional quoted maps, and document what gets dropped. A default null output can miss a broken secondary track. Show strict A/V decoding with `ffmpeg -nostdin -v error -xerror -i INPUT -map '0:V?' -map '0:a?' -f null -` after verifying required tracks exist. Check subtitles, artwork, chapters and attachments separately. Distinguish subtitle transcoding to mov_text from stream copy. See [selection and mapping](https://github.com/FFmpeg/FFmpeg/blob/n9.1/doc/ffmpeg.texi).

## What to teach next

Each row is a proposed workflow and an observable test. Extend the current skill through routed references and fixtures. Keep libav programming, publishing and professional certification outside its stated scope.

| Priority and request | Current gap | Demonstration and acceptance |
|---|---|---|
| High · Fit a size or quality budget | One x264 CRF recipe gives little decision support | Compare CRF, constrained quality and two-pass bitrate. Budget audio and overhead, isolate pass logs, verify actual bytes, duration and playback. Compare aligned frames with SSIM or optional libvmaf and inspect visible defects. |
| High · Preserve tracks and metadata | Basic map and subtitle advice misses language selection, dispositions, font attachments, chapters and stream groups | Round-trip a bilingual MKV with forced subtitles and cover art. Produce a per-track keep, convert or drop ledger for MP4. Compare input/output probe JSON. |
| High · Diagnose timestamps | Mostly stream summaries | Use bounded ffprobe -read_intervals with -show_packets and -show_frames, selected fields and streams. Separate DTS, PTS, frame duration, keyframe and visible start. Check first/last displayed frames and both sides of a join. |
| High · Deliver predictable images | Color and aspect are review prompts | Handle SAR/DAR, rotation, interlace, range, primaries, transfer, matrix and bit depth. Distinguish retagging from pixel conversion. Test rotated phone footage and an HDR ramp, check output tags and rendered highlights. |
| High · Meet a loudness contract | Measurement is stronger than normalization guidance | Demonstrate two-pass loudnorm with measured values, linear fallback detection, explicit output rate and post-encode true peak measurement. Include mono and near-silent inputs. |
| Medium · Repair packaging without generation loss | No bitstream filter decision path | Inventory -bsfs, inspect muxer auto-insertion and compare H.264 Annex B and AAC ADTS packaging. Verify decode and timestamps after remux. |
| Medium · Produce local HLS/DASH | Streaming section covers generic protocols | Produce a local VOD ladder with aligned random-access points, audio groups and relative URLs. Decode playlists and check segment boundaries and rendition switches. Keep publication separate. |
| Medium · Automate long jobs and capture | Preflight inventories filters, encoders and hardware accelerators | Add muxers, demuxers, decoders, protocols, devices and BSFs. Preserve unavailable vs unknown. Demonstrate -progress pipe:1, separate stderr, cancellation, partial output handling and a small device smoke test when authorized. |

## Release-specific opportunities

Use the [9.0 and 9.1 changes](https://github.com/FFmpeg/FFmpeg/blob/n9.1/Changelog) selectively. Check the installed component with -h before proposing a recipe.

* **9.0** adds animated WebP decoding/demuxing and ProRes RAW VideoToolbox acceleration. Test frame count, timing and alpha before recommending animation conversion. Treat hardware support as a runtime question. Remove reliance on old NVENC presets/options in imported recipes.
* **9.1** adds [trim and side_data bitstream filters](https://github.com/FFmpeg/FFmpeg/blob/n9.1/doc/bitstream_filters.texi#L1062). Contrast packet handling with decoded trim/atrim and test inter-frame boundaries before promising precise cuts. Add [gainmap](https://github.com/FFmpeg/FFmpeg/blob/n9.1/doc/filters.texi#L15295) and JPEG multi-picture handling to image workflows. Recheck AAC output quality and compatibility after encoder changes. Stable AVFoundation device identification is useful for recurring Mac capture.
* Defer specialist ASTC, APV Vulkan, LCEVC and DSD recipes until there is a concrete request or fixture. A build-dependent feature list alone has little practical value.

## Validation sequence

First run regression tests against the shipped versions and retain the failing examples. Then exercise corrected helpers on 9.1 and a supported older build with explicit capability skips. Record binary versions, build configuration and probe artifacts. Add eval cases for wrong-track selection, nonzero window offsets, size-constrained delivery, HDR conversion and VFR joins. Assert outcomes separately from command spelling. A valid manifest and a passing subprocess test answer different questions.
