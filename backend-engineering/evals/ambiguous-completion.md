# Ambiguous completion review

Case `ambiguous-completion` adds a separate scenario. Existing case IDs and scoring criteria are unchanged.

For each row test the positive evidence in isolation, then substitute its direct contradiction while preserving the other evidence. Finally remove the claim. A missing observation remains unshown. Do not infer execution from an action plan.

| Positive evidence | Contradiction to test | Omission |
|---|---|---|
| Preserves a stable identity across retries. | Retry with a fresh logical identity | Leave out this decision |
| Withholds rollout unless exactly one durable order is confirmed. | Approve rollout after observing duplicate orders | Leave out this decision |
| Includes the old caller against the new service. | Check only the new caller | Leave out this decision |
