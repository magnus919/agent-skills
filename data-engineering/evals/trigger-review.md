# ETL routing and assertion review

Manual review against the description, 2026-12-24. No harness routing score.

| Request | Expected owner and evidence |
|---|---|
| Recover a CDC feed after its log expired | data-engineering names CDC and sink reconciliation |
| Check partner ingestion before loading the warehouse | data-engineering names ingestion and data quality |
| Backfill weekly aggregates without stale overwrites | data-engineering names backfills and incremental loading |
| Sync an audience through reverse ETL | data-engineering names reverse ETL |
| Clean this feed | Clarify one-off value repair (data-cleaning) versus recurring delivery (data-engineering) |
| Estimate confidence intervals from settlement records | data-scientist, statistical analysis excluded |
| Train a classifier on transaction text | ML development excluded |

## Rubric changes and challenge examples

Keep incremental-load-pipeline-design stable. Accept justified position-based capture alongside overlap. Score deletion evidence, replay, backfill and reconciliation separately. For each new case require visible evidence for each assertion. Use the contrasts below when reviewing paired responses. Withhold a positive verdict when the corresponding step is absent.

| Case | Satisfying evidence | Contradiction | Omission |
|---|---|---|---|
| Incremental | Consume versioned deletes, repeat keyed apply and compare the repaired interval to source | Remove every key absent from a delta | Recommend merge without delete policy |
| CDC gap | Restore current state at a new log boundary and disclose lost transitions | Certify history from current rows | Restart without describing historical coverage |
| API | Follow continuation, wait per throttled item, rebuild after reset in isolation | End on an empty page | Discuss only the first page |
| Restricted reject | Keep diagnostics local and inject markers into bad rows | Forward raw rejects | Describe only valid rows |
| Overlap | Recompute seven ending dates and condition promotion on the old version | Replace newer live writes | Schedule backfill without concurrency semantics |
| Lost response | Confirm A independently and suppress B | Replay both blindly | Mention generic retries |
| Posting swap | Compare signed lines and dispositions against the independent register | Approve matching totals | Recommend checks without identifying the oracle |
