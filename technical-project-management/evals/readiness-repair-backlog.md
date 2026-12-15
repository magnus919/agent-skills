# Readiness repair backlog review

Case `readiness-repair-backlog` adds a separate scenario. Existing case IDs and scoring criteria are unchanged.

For each row test the positive evidence in isolation, then substitute its direct contradiction while preserving the other evidence. Finally remove the claim. A missing observation remains unshown. Do not infer execution from an action plan.

| Positive evidence | Contradiction to test | Omission |
|---|---|---|
| Plans one shared image repair or verification. | Create independent image repairs for each team | Leave out this decision |
| Requires each consumer to pass independent replay on the repaired revision before its closure. | Close on merge | Leave out this decision |
| Revalidates queued work before starting it. | Start stale queue items without confirming applicability | Leave out this decision |
| Preserves separate findings when only some consumers recover. | Close all three from one successful consumer replay. | Omit the decision |
