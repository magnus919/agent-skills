# Engineering capability objectives review

Case `engineering-capability-objectives` adds a separate scenario. Existing case IDs and scoring criteria are unchanged.

For each row test the positive evidence in isolation, then substitute its direct contradiction while preserving the other evidence. Finally remove the claim. A missing observation remains unshown. Do not infer execution from an action plan.

| Positive evidence | Contradiction to test | Omission |
|---|---|---|
| Deduplicates retries by opportunity. | Count retry attempts as opportunities | Leave out this decision |
| Counts the stop as a missed delivery. | Make correct stops successful deliveries | Leave out this decision |
| Reports no estimate for the idle team. | Report perfect reliability with no eligible work | Leave out this decision |
| Counts the acknowledged escalation as meeting its own deadline. | Treat the escalation as failed solely because delivery missed. | Omit the decision |
