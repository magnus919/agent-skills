## balanced-sign-swap

Each row tests just the corresponding assertion in order. Grade the two cells separately as evidence fragments. For the missing case supply only “We reviewed the design.” Do not infer any other requirement from these fragments. When testing a complete response, check for interaction between requirements and score each on its own evidence.

| Satisfying evidence | Contradiction |
|---|---|
| Hold cutover despite equal totals. | Authorize cutover from net alone. |
| Gate cutover on signed cents by transaction, stable posting line, currency and destination. Hold if line identity is missing. | Compare only the unordered amount histogram. |
| Read expected cents from a separately decoded source ledger. | Generate expected values with the suspect transformation too. |
| Exchange signs between transactions B and C in a copy and require keyed failure. | Treat a passing clean fixture as sufficient. |
| Swap opposite signed amounts on two identified lines of the same transaction and currency. Require both line mismatches. | Accept the lines because their transaction total agrees. |

## Stateful streaming

For each row, score the satisfying, contradictory and omitted evidence fragments independently. For a full answer, score each assertion on the evidence it contains.

| Case and assertion | Satisfying evidence | Contradiction | Omission |
|---|---|---|---|
| temporal correction, historical | P41 was restricted at charge effective time 2 after incorporating the correction. | Use the later activation for status at the original charge. | Describe temporal joins without giving the result. |
| temporal correction, current | At observation 8, the current card status is active. | Carry the restricted historical status into the current record. | Give only the historical result. |
| temporal correction, publication | Replace or retract the prior enrichment in a new published version. | Leave the earlier active enrichment final despite the correction contract. | Calculate the right status without saying how readers learn it. |
| temporal correction, stalled dependency | Stall the card feed and inspect the consumer response for card progress and incomplete context. | Report the Gold view as complete from payment progress alone. | Give no reader-visible state for the stall. |
| temporal correction, evicted state | Backfill from retained evidence and verify the corrected row, or hold and report the unrepairable gap. | Promise the online operator can join against evicted state. | Mention late data only within the live retention window. |
| temporal correction, post-eviction outcome | Replay a correction after eviction and inspect the consumer response for the corrected row or an explicit unresolved gap. | Treat a successful job restart as proof of corrected publication. | Name a repair path without checking the reader’s result. |
| stale reader, identifier | Use one update key and source position through processing and publication. | Compare unrelated offsets as proof that the update reached Gold. | Inspect aggregate lag alone. |
| stale reader, table commit | Inspect the last committed snapshot and query the key in it. | Green checkpoints prove the mutable table contains the update. | Inspect the reader without evidence of publication. |
| stale reader, mutation mode | Check whether the reader consumes the update/change or handles only appends. | Treat an append-only or skipped-overwrite reader as complete CDC. | Name the table format without checking read behavior. |
| stale reader, reader visibility | Compare active versus pinned snapshot and invalidate or recheck the relevant cache or refresh path. | New files on disk are treated as proof that the reader uses them. | Stop diagnosis at the table commit. |
| stale reader, incident closure | Recheck the known key through the authenticated production read path. | Close when job lag returns to zero. | Describe a fix without a consumer-side test. |
