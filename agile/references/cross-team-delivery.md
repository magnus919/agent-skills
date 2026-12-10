# Coordinate across teams

Trace a real increment from intent to customer use. Include work and approval
queues, actual owners, and the evidence each handoff requires. Ask which teams
could change, verify, release, and operate a valuable slice on their own.
Repeated dependence is a signal to examine team remit and architecture.
One organizational chart can hide several different constraints.
[DORA's loosely coupled teams guide](https://dora.dev/capabilities/loosely-coupled-teams/)

## Identify the dependency before choosing a response

| Signature | First move | Evidence to inspect |
|---|---|---|
| Every feature passes through teams organized by technical layer | Form a stable group around one user-facing capability, with the skills and operating authority it needs. Test on a real slice before copying the arrangement. | Handoffs, time to integrated evidence, and which change or operational decisions still leave the group |
| Teams compete for a shared reviewer, specialist, or environment | Find the scarce activity and what must stay independent. Make requests complete at entry, reserve capacity by priority when necessary, and develop a second qualified person for repeatable work. | Wait by class of work, repeated submissions, and whether displaced requests wait longer |
| Both sides need compatible changes | Publish the smallest versioned contract with examples and expected failure behavior. Run producer and consumer checks, agree on rollout order, and name the owner and condition for retiring compatibility. | Both supported versions work where exercised, and each team can deploy without corrupting the shared journey |
| The final state cannot safely be split | Name a cutover owner. Limit the change, rehearse it, and agree on the decision point, verification, recovery authority, and the last safe moment to proceed. Route planning and execution details to release-engineering or migration-engineering. | Approved conditions, real run evidence, and the result of exercising the recovery path |
| A gate or supplier has a fixed lead time | Confirm when the approver accepts evidence. Collect anything they can assess early and retain the required final check. Set a latest useful decision date and a viable fallback. | Which risks the early evidence resolves and which still wait for real integration or approval |

Duplicate work can be a fair cost for independence when it is cheap and easy to
keep correct. A shared service can be a fair cost when correctness or scarce
capacity requires it. Evaluate the net effect on customer lead time, blast
radius, operating load, and time spent coordinating. A new service boundary
earns its keep when teams can repeatedly change or ship worthwhile work
without asking each other for permission or waiting for a joint window.

## Resolve a contested shared decision

1. **Express the choices on the same timeline.** Identify the user path,
   immovable constraints and their owners, reserved verification and recovery
   time, and the latest date a dependency can arrive. Mark options as viable,
   conditional on evidence, or already too late.
2. **Protect hard obligations and make trade-offs explicit.** Compare
   resequencing, a narrower launch, a staged compatibility path, a different
   date, or pausing. Compare the affected users and work displaced by each.
   Ask the technical owner to confirm what can be verified. Ask the person
   with approval authority to confirm required gates and fallback conditions.
3. **Get one decision from the person authorized to make the trade-off.**
   The producer and consumer can settle details within their remits. When
   objectives compete across teams, ask the product, program, or risk owner
   to decide within theirs. Bring the concrete decision and trade-off into
   the room. Keep status and coordination records asynchronous.
4. **Make an integrated receipt the basis for onward decisions.** Record the
   contract version, exercised environment, user behavior, result, and
   remaining restrictions. A consumer double can support a local decision.
   A test against the actual service can support the shared integration
   decision. The release still requires its agreed evidence and approval.

Use the [dependency agreement](../templates/dependency-agreement.md) to
record the producer, consumer, evidence, latest useful date, escalation owner,
and fallback.

## When coordination gets busier without improving flow

- **Each board improves and the customer still waits.** Check the same user
  journey across the two boards. Look for deferred integration, duplicate
  counting at handoffs, or work waiting for a shared gate. Use time to integrated
  evidence and availability as the shared signals. Keep team flow measures
  for diagnosing local constraints.
- **A new coordination meeting exposes blockers and none clear.** Take one
  blocker and check that the decision owner attended, had sufficient evidence,
  and could commit scarce capacity. Replace status updates with a direct
  decision request. If the owner lacks authority, escalate one concrete
  trade-off and the consequence of missing the answer date.
- **A dependency keeps coming back.** Distinguish an unused intervention from
  an adopted one that failed. For example, the team may have published a
  versioned contract while environment access remained on a shared calendar.
  Direct the next trial at the remaining cause. Reconsider team or service
  boundaries if several comparable slices still require joint approval.

Before adding teams, verify that the extra team could own a useful slice and
that the shared integration, release, or operational constraint can support
it. Inspect actual user journeys with more than one team involved. Keep
product-wide evidence and direction coherent while teams set their own local
rhythm. Use technical-project-management for project governance and
technical-program-management for cross-project commitments.
[Worked scenarios](worked-scenarios.md)
