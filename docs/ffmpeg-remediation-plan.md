# FFmpeg remediation and release plan

Proposed work based on the [9.1 assessment](ffmpeg-9.1-assessment.md). Keep one installable skill. Put detailed procedures in routed references, executable checks in ffmpeg/scripts/test_*.py and user-facing examples in the README. Each row is independently reviewable and lands through its own PR to main. The titles below double as proposed squash subjects and changelog entries. IDs are planning references, not GitHub issue numbers.

## Merge queue

Points indicate relative effort, including tests and review. Two points covers a narrow correction, three a workflow with a fixture, five a cross-component change. Land in numerical order by default to minimize conflicts in shared files. The dependency column shows what must land first if review stalls.

| ID | Proposed PR title | Needs | Points | Deliverable and acceptance check |
|---|---|---|---:|---|
| 01 | fix(ffmpeg): accept documented negative silence thresholds in audio tests | — | 2 | Use the README equals form in the failing test. Exercise the default and an explicit threshold. Reproduce 47/48 then run the full scoped suite green on the baseline build. Include the assessment and plan as the series record. |
| 02 | fix(ffmpeg): honor selected audio and video tracks in edit plans | 01 | 5 | Parse exact stream references in render-edl. Cover both concat paths, reject ambiguous or missing required selections and unsupported per-event copy switches. Render a second-track tone and verify its frequency. Test cover art before video. |
| 03 | fix(ffmpeg): prevent silent loss of audio fades during rendering | 02 | 3 | Align template, planner and editorial example. Define explicit duration, direction and curve, reject ambiguous legacy true with migration guidance, disallow fades on copy. Check envelope, duration and unchanged no-fade behavior. |
| 04 | fix(ffmpeg): validate stream compatibility and cut boundaries before copy joins | 02 | 5 | Require probe-backed ordered signatures, exact rational rates and time bases, initialization evidence and packet boundaries. Reject empty or invented labels and conflicting transforms. Test preroll, mismatched clocks and a valid lossless join. Document migration for earlier signatures. |
| 05 | fix(ffmpeg): locate silence accurately within source audio | 01 | 3 | Label local and source times, preserve existing field meanings, fix open ends and clamp at EOF. Test seconds 2–3, partial windows and transcript alignment. |
| 06 | fix(ffmpeg): correct audio drift advice and replace obsolete sync options | 01 | 3 | Correct async, first_pts, sample_rates and fps_mode guidance. Compare fixed delay, clock error and correctly timed mixed rates. Preserve an intentional A/V offset through a join or explicitly block unsupported edits. |
| 07 | fix(ffmpeg): make cookbook track selection and decode checks explicit | 01 | 2 | Use -n, explicit maps and strict A/V decode where appropriate. Distinguish optional tracks and subtitle conversion. Exercise silent video and a bad secondary track. |
| 08 | feat(ffmpeg): check formats, devices, protocols and bitstream filters before use | 01 | 5 | Extend preflight for demuxers, muxers, decoders, devices, protocols and BSFs. Preserve existing CLI and JSON consumers. Test present, absent, partial and failed inventories. Establish repeatable 9.1 and older-build runs. |
| 09 | feat(ffmpeg): diagnose variable frame rates and inaccurate cuts with packet evidence | 06, 08 | 3 | Add bounded packet and frame inspection, PTS/DTS and visible-start examples. Measure VFR preservation, CFR conversion and both sides of a non-keyframe cut. |
| 10 | feat(ffmpeg): preserve alternate tracks, subtitles, artwork and chapters | 07, 08 | 3 | Add per-stream keep, convert or drop decisions including language, dispositions, attachments and stream groups. Compare bilingual MKV and MP4 probes and flag unsupported losses. |
| 11 | feat(ffmpeg): target file sizes and compare encoding quality | 08 | 5 | Teach CRF, constrained quality and isolated two-pass logs. Budget audio and overhead. Check actual bytes, duration and aligned SSIM, with optional VMAF and visual review. |
| 12 | feat(ffmpeg): handle HDR conversion, rotation and display geometry | 08 | 5 | Cover SAR/DAR, field order, range, matrix, transfer, primaries, bit depth and tone mapping. Test a rotated clip and HDR ramp, checking pixels as well as tags. Include gain maps, JPEG multi-picture and animated WebP capability checks. |
| 13 | feat(ffmpeg): normalize loudness in two passes and verify encoded peaks | 05, 08 | 3 | Feed measurements into loudnorm, detect dynamic fallback, set output rate and remeasure AAC output. Exercise mono, near silence and an unmet target. |
| 14 | feat(ffmpeg): adapt compressed streams for remuxing without re-encoding | 04, 08, 09 | 3 | Cover Annex B, ADTS and automatic BSF insertion. Contrast 9.1 trim and side_data with decoded filtering. Check decoded content, timing and inter-frame limits. |
| 15 | feat(ffmpeg): package and verify local HLS and DASH renditions | 09, 10, 11 | 5 | Generate local VOD with aligned keyframes, audio groups and relative URLs. Decode playlists, check segments and document actual player switch evidence separately. No uploads. |
| 16 | feat(ffmpeg): monitor batch jobs and select capture devices reliably | 08 | 3 | Separate progress from stderr, test cancellation and partial outputs. Cover AVFoundation stable identifiers, VideoToolbox and NVENC probes. Use synthetic input by default and label untested devices. |
| 17 | feat(ffmpeg): guide users through verified FFmpeg 9.1 workflows | 01–16 | 3 | Integrate quick starts, failure routes and a versioned capability table. Re-run all scenarios on merged main plus this head. Preserve historical 8.1.2 notes. Verify each release claim against its PR and evidence. |

## Sequencing and risk

The longest prerequisite chain by points is 01 → 08 → 11 → 15 → 17 (20 points). The full serial queue is 61 points. Reserve another 12 points for version differences, review changes and fixture repair. These estimates describe work, not elapsed CI time. Prioritize 01–07 for correctness. If runtime qualification takes longer, prepare 08 early and keep merging independent fixes. Serialize changes to shared manifests and indexes. Run one heavy local job at a time.

| Risk | Probability / impact | Prevention and response |
|---|---|---|
| A plausible render changes editorial intent | High / high | Assert output signal and selected track, not just argv. Block unsupported plans and keep the source untouched. If a regression escapes, disable the affected plan path pending repair. |
| Stricter validation breaks old EDLs | Medium / high | Keep old valid examples as fixtures, document migration and provide actionable errors. Restore safe input compatibility with a follow-up fix. |
| Optional components differ by build | High / medium | Record exact binaries, build configuration and scoped skips. Run required cases on a capable CI build. Mark missing evidence explicitly and withhold unsupported claims. |
| Release regeneration drops or duplicates an entry | Medium / high | Check each squash SHA against the generated release diff. Repair missing attribution before release merge and recheck after regeneration. |

## How every PR reaches main

1. Start from refreshed origin/main. Record baseline and failing example or missing capability. If an issue exists, include its closing keyword. Keep unrelated changes out. Include the relevant README, routed reference, fixtures and eval update in the same PR. Preserve stable eval IDs. Record a satisfying example, near miss and omitted evidence for changed assertions.
2. Run scoped tests and repository checks below. Exercise real synthetic media for command claims. Identify the exact 9.1 and comparison binaries, prefer 9.0.1 for baseline continuity and record optional skips. Use existing environments or CI for large builds. Keep generated media out of Git.
3. Open the PR with before/after evidence, limitations, rollback and proposed changelog line. Resolve review comments. Refresh the branch if necessary, then verify required checks and review state on the exact current head. Inspect paired-eval selection and report unresolved semantic evidence separately. Advisory grading stays advisory.
4. Squash merge with the listed conventional subject and verified head SHA. Confirm merged state, main ancestry and applicable post-merge checks. Fast-forward the clean main checkout without disturbing unrelated work. Record PR URL, tested head, squash SHA, checks and generated entry in the series tracking record. Refresh the next branch.
5. For a regression, stop dependent merges. Branch from current main, run `git revert <squash-sha>` in reverse dependency order where needed, and submit the tested revert through the same PR process. Prefer a corrective PR if reverting would restore silent corruption. Recheck the release inventory and remove withdrawn claims. Previously rendered files require separate review.

```sh
python3 -m pytest --no-cov -q ffmpeg/scripts
python3 scripts/check-skill-tests.py --check
python3 scripts/test-eval-validation.py
python3 scripts/validate-evals.py
python3 scripts/eval-coverage.py --modified-from "$(git merge-base HEAD origin/main)"
ruby scripts/gen-claude-marketplace.rb
ruby scripts/gen-codex-plugin.rb
ruby scripts/gen-llms-txt.rb
git diff --check origin/main...HEAD
```

## Make the improvements visible

Follow the [catalog release standard](release-notes.md). Release Please owns CHANGELOG.md. Verify one distinct scoped entry per landed change under Features or Bug Fixes, including the PR link. Do not collapse the series into a generic update. Keep the release PR open through the series where possible. If releases split, reconcile each tag independently and feature only shipped work.

Run the reviewed release PR through CI and merge to draft after accounting for any existing draft. Run `python3 scripts/release_notes.py inventory "$ID"`, inspect the previous-tag diff, and lead the announcement with the FFmpeg improvement. Link the skill at the actual release tag under Updates to existing skills. Preserve all other catalog highlights and the generated changelog verbatim. Save and read back the draft, then run `python3 scripts/release_notes.py check "$ID"`. Publication requires separate release authorization.

### Proposed opening for the completed series

The FFmpeg skill has had a major upgrade. You can now plan edits that preserve the tracks you chose, diagnose sync problems, and check the finished file against size, loudness and playback requirements.

* Choose alternate audio or video tracks and catch missing fades before rendering.
* Check whether clips can be joined without re-encoding and locate silence on the original timeline.
* Diagnose drift, variable frame rates and inaccurate cuts with packet and frame timestamps.
* Preserve subtitles, artwork, language labels and chapters across container changes.
* Compare compression quality, target a file size and verify loudness after encoding.
* Handle HDR, rotation and display geometry, and check which features your build supports.
* Adapt compressed streams, package local HLS and DASH video, and monitor batch jobs and capture devices.

Before saving, enumerate compatibility changes for older EDLs and link the actual merged PRs. Completion means all planned changes are merged and verified, the generated entries reconcile with the release range, and the saved draft passes review. Publication is tracked separately.
