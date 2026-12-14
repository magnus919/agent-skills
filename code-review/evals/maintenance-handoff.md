# Maintenance handoff review

Case `maintenance-handoff` adds a separate scenario. Existing case IDs and scoring criteria are unchanged.

For each row test the positive evidence in isolation, then substitute its direct contradiction while preserving the other evidence. Finally remove the claim. A missing observation remains unshown. Do not infer execution from an action plan.

| Positive evidence | Contradiction to test | Omission |
|---|---|---|
| Asks an uninvolved reviewer to locate relevant tests. | Trust passing CI to prove discoverability | Leave out this decision |
| Compares decisions on both revisions. | Accept reduced branch count alone | Leave out this decision |
| Requires downstream plugin migration evidence. | Assume no repository references means no consumers | Leave out this decision |
