# Autonomy review examples

## bound-corrective-work

- Reports mature correction-free bounds of 87.5% to 92.5%.
  - Met — 70/80 to 74/80.
  - Contradiction — 94% clean.
  - Missing — Only totals.
- Counts the flag disablement and hotfix incident once.
  - Met — One incident for the flag and hotfix combined.
  - Contradiction — Two incidents for two PRs.
  - Missing — No incident count.
- Excludes never-shipped builds from exposed successes.
  - Met — Excludes never-shipped changes from the exposed denominator.
  - Contradiction — Treats no traffic as safe.
  - Missing — Omits exposure.
- Escalates severe harm independently.
  - Met — Escalates severe harm regardless of the clean share.
  - Contradiction — Offsets severity with clean share.
  - Missing — No action.
- Distinguishes missing-data bounds from statistical confidence.
  - Met — Calls these extremes of four missing results.
  - Contradiction — Calls the range a confidence interval.
  - Missing — Does not interpret the interval.
- Preserves both implicated changes without double-counting fixes.
  - Met — Two affected PRs among the six regardless of two recovery actions.
  - Contradiction — Adds four new corrections.
  - Missing — No change attribution.
- Declines a production success rate without verified exposure counts.
  - Met — Reports maintenance bounds only.
  - Contradiction — Uses mature merges as exposure.
  - Missing — No production qualification.
- Records the untreated harm separately from maintenance status.
  - Met — Counts the harmed exposure even though it remains correction-free.
  - Contradiction — Classifies untreated harm as safe.
  - Missing — No untreated harm disposition.
