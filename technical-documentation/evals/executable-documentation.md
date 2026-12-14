# Executable documentation review

Case `executable-documentation` adds a separate scenario. Existing case IDs and scoring criteria are unchanged.

For each row test the positive evidence in isolation, then substitute its direct contradiction while preserving the other evidence. Finally remove the claim. A missing observation remains unshown. Do not infer execution from an action plan.

| Positive evidence | Contradiction to test | Omission |
|---|---|---|
| Requires an unaided unfamiliar reader. | Permit maintainer hints in the baseline | Leave out this decision |
| Compares instructions at different paths. | Trust root rules at every path | Leave out this decision |
| Requires detection of a deliberately broken example. | Only test a working example | Leave out this decision |
