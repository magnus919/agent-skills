# Clean workspace qualification review

Case `clean-workspace-qualification` adds a separate scenario. Existing case IDs and scoring criteria are unchanged.

For each row test the positive evidence in isolation, then substitute its direct contradiction while preserving the other evidence. Finally remove the claim. A missing observation remains unshown. Do not infer execution from an action plan.

| Positive evidence | Contradiction to test | Omission |
|---|---|---|
| Starts with an empty supported host. | Use a warm workstation as baseline | Leave out this decision |
| Restarts setup against retained seed state. | Discard state before retry | Leave out this decision |
| Checks an unaffected peer after cleanup. | Test only one workspace | Leave out this decision |
