# Engineering evidence intake review

Case `engineering-evidence-intake` adds a separate scenario. Existing case IDs and scoring criteria are unchanged.

For each row test the positive evidence in isolation, then substitute its direct contradiction while preserving the other evidence. Finally remove the claim. A missing observation remains unshown. Do not infer execution from an action plan.

| Positive evidence | Contradiction to test | Omission |
|---|---|---|
| Limits local evidence to the exercised scope. | Use patch success as rollout approval | Leave out this decision |
| Classifies restore as blocked. | Treat blocked restore as an observed failure | Leave out this decision |
| Requires a separate accountable launch decision. | Let the assessor authorize launch | Leave out this decision |
| Requires a successful restore demonstration or applicable launch exception before proceeding. | Advance on the patch evidence alone. | Omit the decision |
