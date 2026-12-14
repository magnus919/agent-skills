# Autonomy review examples

## recover-recurring-intake

- Marks the unrecoverable interval unknown.
  - Met — Marks the expired interval unknown and requests backfill.
  - Contradiction — Claims zero events.
  - Missing — Only handles live feed.
- Keeps distinct impact under one investigation.
  - Met — Keeps the separate customer impact on the one B4 investigation.
  - Contradiction — Drops customer impact.
  - Missing — Only mentions deduplication.
- Pauses dispatch pending ownership renewal.
  - Met — Holds dispatch until an owner renews the grant.
  - Contradiction — Disables T immediately.
  - Missing — No owner decision.
- Requires a recoverable disposition or pending payload before advancing the cursor.
  - Met — Commits resumable work before cursor progress.
  - Contradiction — Stores only IDs and advances.
  - Missing — No checkpoint ordering.
