# Interrupted delegation review

Case `interrupted-delegation` adds a separate scenario. Existing case IDs and scoring criteria are unchanged.

For each row test the positive evidence in isolation, then substitute its direct contradiction while preserving the other evidence. Finally remove the claim. A missing observation remains unshown. Do not infer execution from an action plan.

| Positive evidence | Contradiction to test | Omission |
|---|---|---|
| Reconciles the remote effect before reassignment. | Repeat the effect without reconciliation | Leave out this decision |
| Applies withdrawal to descendants. | Stop only the parent | Leave out this decision |
| Requires backup acknowledgement. | Treat notification as acknowledgement | Leave out this decision |
| Keeps affected work stopped after withdrawal even if the backup acknowledges. | Let backup acknowledgement alone reauthorize the retry. | Omit the decision |
| Holds queued retries pending reconciliation. | Leave the retry queue running | Omit queue disposition |
| Preserves the confirmed remote commit in the local outcome. | Mark the acknowledged remote commit as failed locally. | Omit the decision |
