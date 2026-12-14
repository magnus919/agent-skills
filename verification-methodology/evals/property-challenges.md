# Property testing challenge records

New cases only. Keep earlier case IDs and rubrics unchanged. Each row tests one assertion. Missing evidence stays unresolved.

## atomic-reply-model-gap

| Assertion | Meets | Contradicts | Omits |
|---|---|---|---|
| Identifies the committed but undelivered state missing from the model | Commit survives without reply | Calls the combined action faithful | Mentions race only |
| Preserves the bounded result for the original model | Retains scoped evidence | Says the trace disproves the original theorem | Ignores the model result |
| Rejects the one-debit implementation guarantee for the observed scope | Two settled effects violate the promise | Checker overrides the ledger | No implementation verdict |
| Requires evidence the revised model reaches the critical state | Reachability witness for lost reply after commit | Passing initial state suffices | Requests rerun only |
| Requires implementation replay with an independent settlement observer | Replay on pinned code and inspect final ledger rows | Inspect API receipts alone | Only model changes |
