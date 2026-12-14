# Verification system integrity

Freeze intended case IDs independently of discovery. For each shard compare intended, discovered, selected, started and terminal IDs. Report missing, duplicate and unexpected IDs and approved skips. Reconcile retries under one case without discarding the first result. Require an actual assertion result for each unskipped ID. Cancellation or timeout is incomplete even with a terminal ID. Require all mandatory outcomes to pass before recommending acceptance.

Exercise three independent failure channels. Move a required fixture out of discovery and demand an explicit missing ID. Select a known case and then an unknown one and require an empty-selection error. Seed an assertion failure and check both wrapper and governed job status. Interrupt after partial output to verify incomplete evidence cannot pass.

Run a plausible wrong output with the same status as a good result. Require failure for the intended invariant, then pass the correction. Replay original and shuffled orders. Compare matched first-attempt failure rates against the agreed target and measure median and tail duration on the same roster. Reintroduce the seeded regression after optimization or flake repair. Faster runs with lost sensitivity do not qualify.

## Handoff

Record the observed scope, unresolved questions and smallest retest. Use repository-readiness for a combined operation verdict. If unavailable, return the bounded finding directly. Use only approved disposable fixtures for exercises. Where execution is unavailable distinguish a proposed test from observed behavior.

Adapted from Magnus Hedemark, *Repository Readiness for Autonomous Software Engineering*, expanded edition 2 (2026).
