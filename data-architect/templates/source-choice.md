# Which source can answer this decision?

Fill one row per consumer. Ask what would make two plausible answers differ before naming a system. Keep competing definitions separate until their owners resolve them.

| Decision and consumer | Approved meaning and grain | Source, scope and evidence | Decline or escalate when |
|---|---|---|---|
| Sales operations compares Q2 and Q3 | Enterprise conversion v1, one opening per opportunity, 30 complete days, UTC, frozen October 15 | Reviewed opportunity snapshot and metric query for authorized analysts. Reconcile eligible IDs and on-time wins with sales operations | Replacement is ambiguous, immature rows enter the denominator or the snapshot cannot be reconstructed |
| Support asks about one open opportunity now | Current status for one record, including changes since the snapshot | Authorized transactional read by ID under current support access. Check revision and freshness | Caller lacks record access or the result is outside the freshness bound. A quarterly aggregate cannot fill the gap |

## Decision record

- Consumer, decision, approved concept ID/version and accountable domain owner —
- Grain, identity keys, join multiplicity, units, exclusions, calendar and time limit —
- Allowed purpose, caller scope, authorizer and required check at use —
- Current and historical bindings, publisher, release and independently verified snapshot —
- Effective interval [start, end), publication time, expiry and cache invalidation signal —
- Reviewed successor, compatibility checks, affected consumers and safe fallback —
- Conflicting claims, evidence needed to resolve them, decision owner and next check —

Test just before and at the effective boundary. Reconstruct an earlier decision using the revision available then. A later correction can change a restatement without changing what was known. Recheck today's authority before retrieving old records.

Close with a source decision per consumer or a named unresolved dependency. A second authorized consumer may continue if it has independent evidence. Give implementers the record and a counterexample that would falsify the choice.
