## cents-consumer

Each row tests the corresponding assertion in isolation. Compare the two fragments separately. Use “Reviewed.” as an example of an empty candidate answer. For that answer record each assertion as not shown, naming exactly which evidence is absent. Also test a partial answer by omitting one positive cell and equivalent clues. Score every remaining claim independently.

| Satisfying evidence | Contradiction |
|---|---|
| Run 125 cents through the consumer and require 1.25 dollars. | Expect 125 dollars. |
| Track component results separately from the integrated run. | Mark integration passed from two component tests. |
| Independently verify corrected amounts and attribution at the sink and every affected downstream consumer before accepting rollback. | Switch versions and leave the original wrong charge in place. |
| Wait for downstream evidence before promoting. | Promote while the downstream test is pending. |
| Observe a durable write, drop its acknowledgement, discard volatile state and cold restart before redelivering that event. | Retry without a restart and rely solely on volatile deduplication with no durable uniqueness guarantee. |
| Verify exactly one effect across both deliveries in independently observed sink history. | Check only final displayed balance. |
| Verify retry acknowledgement and durable checkpoint advancement, then restart there and process the next event. | Accept endless redelivery. |
| Isolate both integration and recovery from live effects in a replica. | Inject failures into live payments. |
| Fence stale writers at commit and settle outstanding writes before reconciliation. | Reconcile while old writers can commit. |
| Independently trace and verify correction of a faulty write committed immediately before the fence. | Ignore the last commit before the fence. |
| Crash after adjustment commit before completion recording and verify exactly one adjustment in independent history after cold retry. | Retry blindly allowing a second compensation. |
