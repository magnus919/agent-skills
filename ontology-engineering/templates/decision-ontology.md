# Decision ontology worksheet

Copy once per decision and revision. Keep references to authorized evidence instead of copying personal data.

- Decision, consumer, owner, consequence of a false positive and false negative, as-of time, expiry:
- Simpler baseline (lookup, query or governed view) and unmet need:
- Source snapshot and field meanings, storage losses, decision predicates, suspect model defaults and contrast tests:
- Minimum types, relations, identity keys, validity intervals and forbidden inferences:
- For each output record its input locators, rule revision, authority, derivation, unresolved conflicts and review owner:
- Competency question IDs, expected positives, exclusions, ambiguous and missing cases, independent adjudicator, actual results and held-out comparison:
- Dependencies (source, mapping, policy, model, validators), invalidation triggers and previous compatible revision:

## Disposition

Discard the temporary view when the question expires, subject to retention rules. Keep the decision record and evidence pointers under their retention policy. Reuse only after comparing scope, time, source completeness and permissions and rerunning the question suite. Fork when meaning changes. Promote a recurring relation only with a steward, a measured advantage over the baseline, downstream compatibility checks and a tested rollback. Retire obsolete bindings, preserving historical identifiers.

Example — contactFor(order, person, time) answers a dispatch question. It grants no paidBy link. In this example the presence or absence of a dispatch contact has no bearing on refund eligibility. A refund request forks the question, reuses order identity, selects the recipient from that order’s verified settlement for the specific payment being reversed and holds any order lacking payment evidence. This example assumes one settlement per order. With split payments require an authorized allocation and an unambiguous original payment reference for each reversal. Route each to the original instrument according to policy. Hold ambiguous cases. Recipient identification alone never authorizes execution. If historic payments are later recovered, create a new revision and replay the affected orders without rewriting earlier decisions.
