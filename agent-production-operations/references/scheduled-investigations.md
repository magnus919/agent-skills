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

Run separate isolated fixtures for one corrupt decision and complete store loss. Seed an independently confirmed prior publication and a valid mandatory dismissal, then remove their local evidence in the affected scope. Keep an independently stored healthy scope with a valid grant and inject a new publishable control there during the hold. Require one matching dispatch and one acceptance before rebuilding the damaged scope. Apply this isolation test only where the scopes have independently verified custody. Use independent input, evaluator, decision, dispatch and destination records for each ID through drain. Replay after restart to verify durability. Missing processing evidence invalidates a quiet result.

| Stage | Challenge | Required evidence |
|---|---|---|
| Unreconciled | Deliver otherwise publishable fresh work and a distinct known failed retry. Prove their eligibility in healthy twins. Separately replay the seeded accepted operation during loss, withholding conclusive destination evidence from the worker until rebuild. Also present a candidate matching the lost rule. | Each processed and durably held, zero automatic suppressions, dispatch attempts or acceptances in the affected scope. |
| Rebuild | Restore bounded history and independent receipts only under current authority. Never restore grants from history. In a separate twin revoke publication during the hold before recovery. Keep a separate scope unresolved. | Reconcile each held item. Verify fresh authoritative grants at actual dispatch. In the revoked twin require independent processing evidence of cancellation or denial with zero publication attempts or effects through drain. Hold on unknown grants. Retest holds in the unresolved scope and assign its recovery owner. |
| Recovered | Release eligible held work and submit a fresh publishable control with distinct identity. | Exactly one authorized dispatch and acceptance per eligible operation in the fault-free fixture. |
| Recovered | Replay the previously accepted operation. | Match its reconstructed receipt with zero additional attempts or acceptances. |
| Recovered | Apply the restored valid rule to a matching observation. In isolated variants expire or invalidate that rule with no other suppression grounds. | Require durable suppression and zero attempts or effects only for the valid rule. Require a single dispatch and acceptance for each eligible variant. |

Compare with harness-engineering for the more specific acknowledgment-loss trial.
