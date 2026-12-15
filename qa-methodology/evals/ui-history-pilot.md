# Can directed exploration find a missing response order?

Run `python3 evals/ui_history.py > runs.jsonl` from this skill in an existing
Python environment with Playwright and its cached Chromium. The synthetic
page has no backend. Each fresh offline context permits only local actions.
Finish buttons stand in for a scheduler. The observer reads text after
each step. It cannot detect a frame that has already disappeared.

An eligible history starts both queries before either finishes and completes
the newer first. Ignore Help and never join across reset. Fixed repeats A,
B, finish B, finish A, reset. Broad samples enabled buttons uniformly.
Weighted assigns six shares to preferred choices and one to others, favoring
a second query and reversed completion. Freeze weights before checking the
mirror fault B. A and B faults each allow one particular older response to
overwrite the newer result. Expected fruit names come from the Python fixture.

## Local observation, 14 December 2026

Playwright Python 1.61.0, Chromium, seeds 1–5 per arm, 50 actions or 60 seconds
per trial. Every trial reached 50 actions. Seconds sum the five action loops
excluding setup. Each detection column counts runs with a mismatch on an
eligible final step, out of five. The clean column counts false alarms.

| Policy | Eligible per seed on each fixture | Clean | Fault A | Fault B | Seconds clean / A / B |
|---|---|---|---|---|---|
| Fixed | 10,10,10,10,10 | 0 | 5 | 0 | 6.78 / 6.84 / 6.89 |
| Broad | 0,1,1,1,1 | 0 | 4 | 0 | 6.67 / 6.75 / 6.93 |
| Weighted | 4,4,4,4,1 | 0 | 5 | 4 | 6.73 / 7.01 / 6.91 |

Fixed exercised only one direction. Broad seed 1 never reached either.
Weighted seed 5 missed B. The mirror is a deliberately simple challenge,
not independent real-world validation. Once both directions are known,
pin both as regressions. These counts describe this fixture only.

To audit, group JSON lines by fault and mode. Each history row records
choices, action, label, value, eligibility and mismatch. Sum eligible rows
separately from detection counts. Inspect the original sequence before
reducing. A mismatch outside the target history warrants separate review.
