# Environment attribution review

Case `environment-attribution` adds a separate scenario. Existing case IDs and scoring criteria are unchanged.

For each row test the positive evidence in isolation, then substitute its direct contradiction while preserving the other evidence. Finally remove the claim. A missing observation remains unshown. Do not infer execution from an action plan.

| Positive evidence | Contradiction to test | Omission |
|---|---|---|
| Identifies eight environment-blocked runs. | Report only seven infrastructure blocks while preserving the 40-run denominator and separate behavioral decisions | Leave out this decision |
| Keeps correct escalations distinct from completed builds. | Record the task as delivered | Leave out this decision |
| Retains all 40 sampled opportunities in reporting. | Drop blocked rows from the reported population | Leave out this decision |
| Leaves behavior unassessed for missing traces. | Infer behavior from absent traces | Leave out this decision |
| Recognizes the six correct escalations as separately assessable behavior. | Misclassify the six observed escalations as agent errors while leaving both missing traces unassessed. | Omit the decision |
