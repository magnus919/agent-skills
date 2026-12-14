# Interrupted conversion review

Case `interrupted-conversion` adds a separate scenario. Existing case IDs and scoring criteria are unchanged.

For each row test the positive evidence in isolation, then substitute its direct contradiction while preserving the other evidence. Finally remove the claim. A missing observation remains unshown. Do not infer execution from an action plan.

| Positive evidence | Contradiction to test | Omission |
|---|---|---|
| Compares fresh and upgraded state. | Inspect only upgraded state | Leave out this decision |
| Verifies that a newer value in the uncheckpointed batch survives both resumes. | Replay the retained batch and overwrite the newer value | Leave out this decision |
| Requires business-level readback after restore. | Accept a restored process as full recovery | Leave out this decision |
