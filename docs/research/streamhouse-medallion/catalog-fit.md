# Where this expertise fits in the skills catalog

[Research index](README.md) · [Evidence](evidence.md)

## Recommendation for review

Keep the existing breadth and entry points of **data-architect** and **data-engineering**. Add Streamhouse and continuous medallion as routed specialist references within those skills. Use the architecture reference when a request concerns continuously refreshed business state, refinement layers, or live and historical serving. Use the engineering reference when it concerns event-time processing, mutable changelogs, or reader-visible recovery. Keep the current routes for scheduled and triggered pipelines, warehouse and lakehouse design, CDC, reverse ETL, and the other practices these skills already teach.

| Existing owner | Observed coverage | Candidate extension |
|---|---|---|
| [data-architect](../../../data-architect/SKILL.md) | Already routes medallion, lakehouse, and streaming. Its [architecture patterns](../../../data-architect/references/architecture-patterns.md) already discuss quality layers, freshness, and batch versus streaming. | Add a specialist reference for refinement, execution cadence, serving, freshness budgets, dual projections, and migration. Link to it from the existing lakehouse and streaming sections and the skill's reference table. |
| [data-engineering](../../../data-engineering/SKILL.md) | Already covers CDC, incremental pipelines, publication and repair, including an [independent replay-oriented research bundle](../etl-reliability/README.md). | Add a specialist reference for event-time windows, retractions, stream joins and materialized views, and connector-dependent publication. Route to it for those symptoms. Link back to the [existing recovery guidance](../../../data-engineering/references/orchestration-and-recovery.md) and [replay template](../../../data-engineering/templates/replay-plan.md) for the shared recovery workflow. |
| [site-reliability-engineering](../../../site-reliability-engineering/SKILL.md) | Owns service-level and incident methodology. | Route here for defining and operating SLIs and escalation. Keep watermark, checkpoint and table-maintenance failure modes with the data pipeline owner or a named tool skill. |
| [ml-engineering](../../../ml-engineering/SKILL.md) and [warehouse agent context research](../warehouse-agent-context-qualification.md) | Adjacent consumers need point-in-time features, provenance, permissions, and independent query verification. | Reuse these boundaries for online/offline feature parity and operational agent reads. Keep domain actions and authorization in the owning service. |

An inventory of tracked skill entry points found no standalone Apache Kafka, Flink, Iceberg, Delta Lake, Hudi, Paimon, Fluss, or Debezium skill by directory name. Topics may exist within other skills. Candidates have distinct jobs. A Flink operator needs checkpoint/savepoint restore, state compatibility and runtime diagnosis. An Iceberg operator needs catalog and engine interoperability, snapshot and manifest maintenance, and writer-safe recovery. A CDC operator needs connector bootstrap, slot management, schema evolution and resume. A single Streamhouse tool skill would have to cover several distinct interfaces without a single executable contract. Test one named operational job against a real pinned stack before adding its entry point. [Catalog boundary rules](../../../agent-skills/references/skill-boundaries.md)

## Discovery and behavior probes

| Prompt | Likely route | What would count as evidence |
|---|---|---|
| “Do we need Streamhouse for reports refreshed every 15 minutes and occasional dispute lookups?” | data-architect | Elicits action deadlines and access patterns, compares scheduled incrementals or source API with streaming, proposes a measurable architecture decision |
| “Design Bronze, Silver, and Gold for append-only events and mutable customer CDC” | data-architect, then data-engineering | Declares event and entity grain, preserves mutable operation semantics, chooses access and retention per layer, and defines corrections |
| “Gold is stale with zero Kafka backlog and fresh Bronze” | data-engineering | Checks checkpoint, table commit and reader visibility before prescribing a broker change, with observable closure evidence |
| “Our Iceberg Spark reader misses deletes after an overwrite” | data-engineering now, named tool skill if later supported | Verifies connector and read mode, explains append-only limitations, chooses an appropriate changelog or reconciliation path, and tests delete/overwrite explicitly |
| “Restore Flink from a savepoint after changing stateful operators” | Named Flink operations if available | Pins versions, tests operator state compatibility and sink recovery on a real runtime |
| “The fraud assistant sees fresh payments but old card status” | data-architect plus service owner | Surfaces per-dependency provenance, distinguishes unknown from absent, tests an authoritative write precondition and idempotency |
| “Give me today's historical account dataset with an approved schema” | Existing analytics/data-product route | Uses the requested dataset contract and verifies freshness fit without expanding into a streaming design |

Keep trigger probes separate from output-quality cases. Reuse existing case IDs and add targeted assertions if a later skill revision adds behavior beyond the current evals. Good near misses include an answer that declares exactly-once because checkpointing is on, treats skipped Iceberg snapshots as complete CDC, retries an external action with a new ID, or presents a composite publish time as proof that card status is current. Grade observable outputs such as a source cutoff, explicit failure policy or a reconciled test result. Runtime effects require execution or independent evidence.

Use paired discovery probes to check that the new reference loads on relevant requests and existing references still load for adjacent requests. Include ordinary warehouse design, scheduled incremental ETL, standalone CDC and replay, and a Streamhouse request that ultimately fits a scheduled or direct-source path. This bundle records the assessment and leaves implementation for a separate decision.

## What would materially improve the catalog

The current checkout already asks for replay, ordering, compatibility, freshness, and distinctions among streams, snapshots, and analytical history. The `event-driven-product-recovery` architecture case covers much of that ground. The `stream-checkpoint-trimmed-pending` engineering case already tests sink commit before acknowledgement and lost history. The addition earns its place where it changes a recommendation, a diagnosis, or the evidence required for acceptance. [Architecture evals](../../../data-architect/evals/evals.json), [Engineering evals](../../../data-engineering/evals/evals.json)

| Priority | What the current guidance leaves open | Outcome an enrichment should produce |
|---|---|---|
| 1. Architecture choice | The existing architecture guide gives a broad overview of latency bands and example stacks. Continuously maintained products benefit from an additional decision aid when one workload needs several freshness and consistency contracts. | A decision record that chooses quality boundaries, processing cadence, and serving independently. An agent can recommend scheduled incrementals for reports, an authoritative API for occasional lookups, or a continuously maintained projection when the workload earns it. It shows how to measure those choices at the consumer. |
| 2. Stateful correctness | CDC guidance already handles cursors, snapshot handoff, deletes and replay. An agent still needs a method for event-time progress, idle partitions, late corrections, temporal joins, and updates or retractions over an already-published result. | A design that traces a change through initial output, late update, deletion and replay. It names the resulting view at each step, retention and state limits, and the exact reader contract required to deliver corrections. |
| 3. Operational diagnosis | Existing recovery guidance protects what was delivered. A job can be healthy while a reader is stale, or a recent publication can contain a lagging dependency. | An incident response that follows a known change from source through processor, sink commit and reader. It identifies the first divergent boundary and verifies the fix at the actual endpoint. |
| 4. Safe consumer handoff | Warehouse-agent cases already route stale records to authorized live sources. Multi-input operational context adds independent progress and write-time preconditions. | A read contract that distinguishes current, stale, partial and unknown context per dependency. A consequential write uses the domain authority and a stable operation identifier. Reuse existing agent and API guidance for the consumer side. |

Reuse the source, destination and replay templates. Extend them only where a continuous path needs observable information they cannot already capture, such as event-time and correction policy, reader-visible versions, and independent receipt of multi-sink publication. Qualify those fields in a worked example before creating a new template. [Existing pipeline resources](../../../data-engineering/SKILL.md)

## Evidence to review before enrichment

- **Baseline discovery and behavior.** Compare the same named, symptom-led and adjacent requests against the existing catalog and the proposed references. Evaluate which skill and reference loaded, the decision reached, and the evidence the agent requests. Use existing CDC recovery and live-source fallback cases as controls.
- **Worked case and reader qualification.** Compare late correction, deletion, replay and source stalls against expected consumer results at named cutoffs. For a runnable tool workflow, pin the actual writer and reader and reproduce mutations, maintenance and a fault at the commit boundary.
- **Independent tool demand.** Evaluate standalone operator skills only when a recurring direct job, distinct installation prerequisites and an executable workflow justify maintenance.

The [follow-up qualification](qualification.md) records the catalog baseline, dispute fixture, pinned table trial and demand search. The [implementation plan](implementation-plan.md) defines discovery and behavior checks for the two additive references.
