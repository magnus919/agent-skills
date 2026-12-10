# Worked scenarios

These fictional cases show what an Agile decision can look like when progress,
approval, and user outcomes diverge.

## Start an authorization renewal pilot

A team has six weeks to reduce expired authorizations. Its first slice lets
one pilot group renew one type of authorization, with access checks and an
audit event. The sponsor owns the deadline and privacy decision, the product
owner can defer secondary notifications, and the team owns the design.
The compliance owner must confirm the audit interface by Friday. If the
deadline slips, exercise the working path with dummy records and hold live
rollout. Inspect successful renewals and a readable audit record before
expanding.

## Recover a release with rising scope

Eight slices are done, the release grew from twelve to fifteen, and throughput
has recently been one or two slices per week. Seven slices remain and the
external date is three weeks away. Under stable scope and rates, the
scenarios are three or six additional slices. Ask the product owner and
customer to agree on a useful release at or below the conservative three.
Keep approval and quality obligations visible and check the external
dependency by Tuesday. Report Done, approved, and deployed work separately.
Reforecast when scope, rate, or dependency timing changes.

## Recover trust after repeated carryover

Three recent items all waited for specialist review. The team tests early
scheduling for two weeks and tracks both wait and whether another team was
displaced. A director asks for attributed comments from the retrospective.
The facilitator shares the approved trend and decision request with the agreed
audience. At the next retrospective the team discovers it booked early
review on two of seven eligible items because requests had to be complete
before a slot could be reserved. The attempted change had low exposure.
Trial a provisional slot plus a deadline to submit evidence, with the
specialist's agreement. Continue to track queue movement and missed slots.

## Resolve conflicting explanations without dropping support coverage

A municipal appointment team misses two Sprint Goals. Support cites surprise
interruptions, the product owner cites sizing, and developers cite access
to a shared test environment. A sponsor proposes replacing Scrum with Kanban.
Three completed and two unfinished examples reveal one genuine emergency
and two items waiting two days for the environment. The traces support both
explanations and leave the forecast effect uncertain.

Keep the emergency path. For two Sprints, admit routine work through a shared
queue and log urgent displacements and days blocked on the environment.
Suppose emergency response holds and urgent displacement falls, but more
goal items wait for testing. Keep the intake policy provisionally and ask
the environment owner for a trial reservation or self-service option.
Compare wait and missed checks across both teams before keeping the change.
If arrival variability still prevents meaningful Sprint Goals after the
environment improves, test whether pull can better protect the service.

## Release one change with two teams and a fixed supplier window

A benefits portal must show current coverage before enrollment opens.
A data team and a portal team report rising completion counts. Their last
live integration used the existing coverage path three weeks ago. The provider
will enable the new coverage feed on day eight. The privacy approver needs two working days
after live reconciliation. Launch is on day ten and rollout must start at
the beginning of that day.

Set the latest useful date for real reconciliation evidence to the end of
day seven so days eight and nine remain available for approval. A stub can
help the portal team exercise fields and failure behavior, but it cannot
satisfy the approval. Ask the provider by day four whether it can supply
the real feed early enough and reserve both teams to reconcile it. Ask
the product owner to choose a preapproved existing coverage path by day
six if the supplier cannot commit. Confirm an owner and support script for
customers whose coverage requires manual confirmation. The privacy approver
retains release authority for the new path. Roll out that path later only
after reconciliation and approval. Replace separate completion reports at
the shared checkpoint with the user journeys each option can actually serve.

## Repair the XP trial when fast checks give the wrong answer

A store inventory team raises its merges from eight to sixteen over two
comparable weeks. The visible build gets faster. Reports of incorrect pickup
availability still rise, and operational rework consumes more of the team's
week. The team suspects either the inventory examples or integration tests.

Trace the failed journeys to confirm which deployments and rule changes
were involved. Two regressions both pass the team's stubbed tests but
appear when inventory is deducted concurrently. Pair with someone from
store operations to describe an independent expectation. Run one check
against a representative service boundary, confirm it catches the known
bad behavior, then repair the rule. Keep the fast checks and hold expansion
of the affected release while verifying the repaired journey. At the
next checkpoint compare time to trustworthy feedback, failures among
comparable releases, and operational rework. Sixteen merges tell you that
integration activity increased. The pickup decision requires evidence about
whether the stock shown to one customer can actually be set aside.
