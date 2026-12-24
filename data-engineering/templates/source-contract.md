# Source contract — filled example

| Decision | Settlement feed |
|---|---|
| Owner and purpose | Partner operations supplies daily payment postings for Finance |
| Scope and grain | Tenant north, UTC day 2026-12-01, one logical record per payment ID |
| Observation | Producer closes a versioned batch with a signed inventory, expected row count and totals by currency. Capture immutable versions before starting |
| Completeness | Require final marker and all listed objects. Empty day needs a separate zero-activity receipt |
| Mutation and lateness | Backdating unbounded. Corrections arrive as numbered replacement batches. Daily comparison to partner register. Reversals have explicit IDs |
| Permitted projection | Opaque payment ID, approved account code, timestamp, currency, signed minor units. No free text outside partner boundary |
| Recovery | Protected cursor reference control/settlement/42. Partner can reissue for 30 days. Escalate to Finance before expiry |
| Acceptance | Reconcile every line and approved exclusion. No pending postings. Finance approves version switch and owns reversal |
