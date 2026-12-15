# Can directed exploration find a missing response order?

Run `python3 evals/ui_history.py > runs.jsonl` from this skill in an existing
Python 3.11+ environment with the optional dependency in `evals/requirements.txt`
and its cached Chromium. The synthetic
page has no backend. Each fresh offline context permits only local actions.
Finish buttons stand in for a scheduler. The observer reads text after
each step. It cannot detect a frame that has already disappeared.

An eligible history starts both queries before either finishes and completes
the newer first. Ignore Help and never join across reset. Fixed repeats A,
B, finish B, finish A, reset. Broad samples enabled buttons uniformly.
Weighted assigns six shares to preferred choices and one to others, favoring
a second query and reversed completion. Freeze weights before checking the
mirror fault B. A and B faults each allow one particular older response to
overwrite the newer result. The observer derives the expected label and fruit from the dispatched
sequence independently of the page. Startup checks include a joint rollback
of both fields and a cleared result. An async timeout interrupts the action
loop, preserves completed observations and stops comparison. Setup and
cleanup are outside that budget. An incomplete record keeps the pending
choice, dispatch status and any observed label separately. A confirmed
click can establish schedule eligibility without establishing its result.
Counts include only fully observed steps. Never infer failed dispatch from
a click timeout.

## Local observation, 14 December 2026

Playwright Python 1.61.0, Chromium, seeds 1–5 per arm, 50 actions or 60 seconds
per trial. Every trial reached 50 actions. Seconds sum the five action loops
excluding setup. Each detection column counts runs with a mismatch on an
eligible final step, out of five. The clean column counts false alarms.

| Policy | Eligible per seed on each fixture | Clean | Fault A | Fault B | Seconds clean / A / B |
|---|---|---|---|---|---|
| Fixed | 10,10,10,10,10 | 0 | 5 | 0 | 7.58 / 7.52 / 7.42 |
| Broad | 0,1,1,1,1 | 0 | 4 | 0 | 7.29 / 7.42 / 7.70 |
| Weighted | 4,4,4,4,1 | 0 | 5 | 4 | 7.54 / 7.24 / 7.14 |

Fixed exercised only one direction. Broad seed 1 never reached either.
Weighted seed 5 missed B. The mirror is a deliberately simple challenge,
not independent real-world validation. Once both directions are known,
pin both as regressions. These counts describe this fixture only.

To audit, group JSON lines by fault and mode. Each history row records
choices, action, label, value, eligibility and mismatch. Sum eligible rows
separately from detection counts. Inspect the original sequence before
reducing. A mismatch outside the target history warrants separate review.

## Guidance checks

Pre-review screen (before clarifying joins by dispatch ID) with llama-cli, Gemma 3 12B IT Q4_K_M, context 4096, seed
7637, four threads, temperature zero, single turn, 320 generated tokens.
Supply one reference (first 6500 characters) as guidance and ask for a
direct answer under 100 words. Compare the earlier property guide or
corresponding template at a0232784 with the generated UI guide or revised
template. These are selected excerpts, not automatic routing tests.

On initial transfer questions the model favored an already dominant
action, inferred a fault from missing evidence and proposed the wrong
response order. The revised advice names the starved action, separates
missing evidence from failure and orders replies by age. Fresh paired
questions reviewed with arm labels hidden produced these observations.

| Challenge | Earlier answer | Revised answer |
|---|---|---|
| Dominant View, unselected Retry, correctly blocked Purge | Targeted Retry with an attempt cap | Targeted Retry and kept policy blocks, but omitted a numeric cap |
| 30 selections, 22 dispatches, 19 transitions | Correct counts, unclear verdict basis | Linked gaps to observation and deadlines, but misstated a subtraction despite correct counts |
| Overlapping downloads, only first receipted, two snapshots | Assumed likely second success | Kept both second completion and intervening badge visibility unknown |
| Account switch with transient overwrite | Completed older first | Rendered newer first and rejected a late overwrite |

Treat these as diagnostic examples. Keep the numeric budget and check
arithmetic independently. No model verdict qualifies an actual product.
