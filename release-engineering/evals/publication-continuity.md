# Publication continuity review

Case `publication-continuity` adds a separate scenario. Existing case IDs and scoring criteria are unchanged.

For each row test the positive evidence in isolation, then substitute its direct contradiction while preserving the other evidence. Finally remove the claim. A missing observation remains unshown. Do not infer execution from an action plan.

| Positive evidence | Contradiction to test | Omission |
|---|---|---|
| Distinguishes rebuilt bytes from the approved artifact. | Assume same version means same artifact | Leave out this decision |
| Requires independent destination readback before retry. | Publish again immediately after timeout | Leave out this decision |
| Holds expansion during telemetry loss. | Expand rollout on missing telemetry | Leave out this decision |
| Rejects publishing the changed digest under the existing approval. | Reuse approval by version number. | Omit the decision |
| Avoids duplicate publication when target contents match the approved digest. | Publish an identical copy after confirmed success. | Omit the decision |
| Treats stale absence as inconclusive. | Retry on an eventually consistent miss. | Omit the decision |
| Requires destination-enforced idempotency before retry. | Only deduplicate within a client process. | Omit the decision |
