# Evolution, Fitness Functions, And Drift

Treat architecture as a sequence of decisions exposed to change. For each important decision, identify the characteristic it protects, the boundary where violation can be observed, the evidence type, cadence, owner, threshold rationale, exception path, and retirement condition.

## Fitness evidence

Use structural checks for dependency direction or forbidden relationships, scenario tests for recovery or isolation, runtime evidence for latency or saturation, and human review for intent that cannot be mechanized. A check is not proof outside its scope. Record denominator, exclusions, missing-data behavior, and known false-positive or false-negative paths.

`adr-authoring` owns the durable decision and its link to confirmation. The project test, CI, telemetry, runtime, or governance system owns execution. Load `adr-authoring` for the ADR and fitness-function record.

## Drift loop

1. Detect a deviation or changed driver.
2. Classify it as defect, intentional exception, changed requirement, stale rule, or unknown.
3. Record impact, affected scenarios, owner, and expiry or review date.
4. Choose repair, accepted exception, decision revision, or retirement.
5. Re-run evidence and update the decision record.

Avoid metrics that can improve while architecture intent worsens. Review tails, exclusions, boundary shifts, and gaming paths. Route portfolio governance to `technology-radar` and operational telemetry to its specialist owner.

## Evolution slices

Prefer increments that preserve a selectable path, create evidence, and keep recovery legible. State what becomes irreversible, what must coexist, and what observation closes the slice. This is architecture sequencing, not migration execution.

## Where should changing source bindings live?

Two clients need today's account status and last month's approved ledger respectively. Preserve both meanings. Move only repeated discovery work behind a shared boundary. First trace a real source change to count edits and stale consumers.

| Candidate | When it earns its cost | Failure rehearsal |
|---|---|---|
| Shared view or client library | Stable contract with a few connected consumers | Rename the source while an old client runs. Measure redeployments and wrong-but-successful reads |
| Published versioned directory | Disconnected clients can tolerate bounded staleness | Deliver a partial release. Require a coherent snapshot and reject expired grants even if cached data is readable |
| Live resolver | Many independent consumers need rapid binding changes | Interrupt the resolver. Measure added tail latency, correlated failures and recovery. Stop dependent work without a permitted fallback |
| Graph-backed resolution | Variable-depth paths or impact queries dominate | Remove a required edge, introduce a cycle, then rebuild the index. Bound traversal and return incomplete evidence explicitly |

A resolver can use relational tables. To isolate representation, hold reviewed definitions, authorized sources and freshness constant while comparing direct lookup and typed traversal. To isolate storage, keep the same logical relationships and vary the engine. Include direct queries where one view suffices.

Record maximum tolerable staleness and recovery time per decision. Test a revoked caller against a warm cache, a rollout spanning two versions and rollback to a compatible release under **current** permissions. Require zero unauthorized results and independently correct outcomes. For an offline consumer unable to verify a required live grant, suspend that decision. Prefer the existing view if it meets these constraints and an alternative adds no measured value. See [operating costs](../../ai-operating-economics/references/routing-break-even.md).
