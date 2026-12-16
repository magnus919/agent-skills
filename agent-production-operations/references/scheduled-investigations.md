# Operating a recurring investigation

Start with one decision a named person can make. For a dependency review, ask whether a changed dependency affects a supported path. Compare a scheduled sweep (catches missed notifications), an event trigger (low delay) and a hybrid (events plus a periodic reconciliation). Pick the cheapest cadence inside the decision deadline. Use the scout operating contract before enabling any schedule.

Before any discovery read, establish the authorized project, identity, purpose and allowed fields from the current grant. If ambiguous, stop before accessing data and ask the source owner. The confirmation exception below applies only to reads already inside that verified scope.

Confirm the target, scope, and rollback path before acting. Read-only discovery may proceed without confirmation.

1. Verify the current observation grant, project, purpose and permitted fields with the source owner. Require a fresh source, complete interval coverage and traceable evidence that a known control traversed ingestion and was processed correctly by the evaluator for this interval. Check required delivery independently. Missing processing or delivery evidence is a coverage failure even with healthy ingestion. A healthy empty interval can end quietly. A missing source, stale feed or failed control leaves coverage unknown. Preserve the last covered boundary and notify the fallback owner by the agreed deadline.
2. Check for changed inputs before buying a sandbox. Give each investigation a time, spend and retry ceiling. Recheck grants and pauses at dispatch, including delayed wakes (see event-driven operations). A read grant cannot authorize creating tickets, contacting users, changing code or scheduling another job. Hold those transitions separately.
3. Classify candidates against the finding register. Report the smallest actionable evidence, consequence, alternative explanation and requested decision. Reserve an urgent route independent of shortlist capacity. Record skipped, investigated, deferred and failed intervals separately. Reconcile receipts on a timer even when no wake arrives.
4. At review, compare verified improvements, missed serious findings from sampled skips, interruptions and cost against the prior process. If a weekly review repeatedly consumes hours without changing a decision, test a narrower trigger in shadow. Suspend on revoked access or unsafe behavior. Requalify after source, owner or policy changes. For retirement, reconcile pending findings with a successor, disable authorized triggers, revoke obsolete grants through their owner and apply retention rules. Verify no orphaned wakes remain.

Finish with a disposition and next owner for every uncovered interval. For permission questions use ai-governance. For preliminary check design use harness-engineering.

## Recovery drill

In isolated fixtures corrupt one decision, then remove the entire store in a separate trial. Verify at independent sinks through queue drain that all publications for unreconciled history pause, including apparently new work and retries. Verify suppression remains disabled for the affected history. Rebuild a bounded interval using authorized snapshots and independent receipts. Require an owner for unknown history and verify the next control observation. Use agent-evals-and-observability for fresh-session trials.
