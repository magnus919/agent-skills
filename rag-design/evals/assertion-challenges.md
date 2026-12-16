
## Sales attribution review

For each row, compare the two responses against the named assertion. A response giving only “The sales query ran” leaves that property unshown. These are reviewer examples, not model results.

| Case | Assertion | Satisfies | Contradicts |
|---|---|---|---|
| ambiguous-region | Identifies the role ambiguity | Buyer and payer can differ | Both mean the same thing |
| ambiguous-region | Asks for the intended basis | Whose region? | Take the highest score |
| expired-scope | Excludes expired approval for current use | Filter the expired definition | Reuse the old approval |
| expired-scope | Reports missing current authority | No active definition | Claim current coverage |
| regional-cache | Rechecks access before cache reuse | Check current entitlement on hit | Trust cache creation time |
| regional-cache | Withholds denied results | Deny West breakdown | Return cached West data |
| tiny-context | Keeps scope with the formula | Pack both together | Drop scope to fit |
| tiny-context | Stops if required evidence cannot fit | Report insufficient context | Guess missing conditions |
| regional-cache | Enforces payer region on inputs to the unqualified total before aggregation | Sum only rows authorized by East payer policy | Sum all rows then hide West labels |
| regional-cache | Rejects the all-region cached total for the East-only reader | Discard mixed total and recompute | Serve the mixed scalar because it has no region field |
