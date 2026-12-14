# Consumer qualification

Trace each schema or event from definition through generated clients, deployment manifests and actual readers. Pin roots and generated artifacts against the build receipt. Keep unlocated consumers as explicit gaps with a discovery owner. File ownership alone misses downstream users.

For each rollout step enumerate reachable producer and consumer pairs including rollback. Start with the known good pair. Exercise each mixed pair on a representative user invariant before the final combination. Mark impossible pairs with ordering evidence. A schema fixture change should select every affected reader even if no reader files changed.

Index observations by input. Walk downstream edges once per node, including cycles. Invalidate dependent results when an upstream input changes. Preserve unrelated qualifications only with unchanged inputs and fresh evidence.

## Handoff

Record the observed scope, unresolved questions and smallest retest. Use repository-readiness for a combined operation verdict. If unavailable, return the bounded finding directly. Use only approved disposable fixtures for exercises. Where execution is unavailable distinguish a proposed test from observed behavior.

Adapted from Magnus Hedemark, *Repository Readiness for Autonomous Software Engineering*, expanded edition 2 (2026).
