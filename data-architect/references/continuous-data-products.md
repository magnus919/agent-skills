# Continuous data products and medallion architecture

Use this reference to decide whether and where to continuously refine and serve business state. It covers Streamhouse proposals, streaming medallion designs, and consumers with different requirements for freshness, availability, historical evidence, and authority. For general warehouse design use [Architecture patterns](architecture-patterns.md). For event contracts, replay and consumer recovery use [Event-driven data products](event-driven-data-products.md).

## Choose refinement, cadence, and delivery separately

Medallion describes logical quality boundaries. Bronze preserves source-aligned input and its provenance within retention policy. Silver provides reusable conformed facts and entities with declared grain, keys, and correction rules. Gold publishes a business-ready contract with an owner, use, and quality and freshness objectives. A layer can be a stream, table, or view. Materialize it when replay, isolation, governance, or access justifies the cost.

Streamhouse is a working-group term for continuously capturing, transporting, transforming, governing, and serving current business state. Treat it as an architectural option. Its value depends on the required service levels and access paths. A lakehouse can support historical tables as well as incremental computation. Domain systems still determine authoritative state and write preconditions.

1. For each decision state the consumer, required facts, maximum usable age, acceptable partial results, and read latency. Name the authoritative source and what should happen when a required input is late or unavailable.
2. Choose the lowest complexity path with evidence that it can meet that contract. Compare a scheduled or triggered increment, a bounded micro-batch, continuous state, and a direct service read where authorized. Include peak behavior and recovery, as well as normal processing cost.
3. Specify the output shape independently. An append history, keyed current view, row-level change feed, as-of view, and close-of-period snapshot expose different facts. Each output needs a cutoff, correction behavior, and ownership.
4. Add another projection when the consumer needs it. If a fast projection and historical table coexist, state how their claims align through a version or position, who reconciles them, and how readers learn about divergence.

| Consumer need | Useful starting point | Evidence to escalate |
|---|---|---|
| Stable scheduled close | Incremental scheduled transformations and versioned publication | A named consumer needs a provisional earlier view and accepts published corrections |
| Occasional current record lookup | Scoped authoritative service API, alongside existing reporting | Cross-source volume or composition prevents the API path from meeting the decision deadline |
| Bounded near-real-time analytics | Triggered incremental processing or micro-batch publication | Commit, merge or reader delay misses the specified freshness under representative load |
| Sustained operational decisions | Replayable inputs, stateful continuous computation, and a read interface suited to the request | The supporting experiment proves reader visibility, correction and recovery at the required service level |

## Specify reader evidence and failure behavior

Measure source-commit to first correct read at the actual consumer endpoint, including capture, backlog, watermark or join waits, sink commit, view refresh and cache. Define the expected outputs from the reader contract. A complete change feed owes each promised mutation. A current-state view owes the required state through each promised cutoff and may coalesce superseded mutations if the contract permits it. Coalescing does not restart the oldest applicable deadline. Count missing or incorrect required results as misses at their deadlines, including results never seen. Track query latency separately.

For changes announced ahead of their effective time, measure commit-to-ingestion or staging separately from effective-time-to-first-correct-active-read. Verify the staged version through an auditable source position or a schedule-aware interface. A correct read of the previous active version only verifies the activation boundary before the change is due. Define how late-arriving changes are reported and corrected.

Expose per-input observed-through positions or a coherent publication cutoff bound to the specific snapshot or generation the consumer received. Return the matching metadata through the same read, including on cache hits. Processor progress, a new table commit, and an empty broker backlog are diagnostic signals rather than evidence about the returned version. Distinguish quiet inputs from stalled ones by confirming source progress positions downstream on the dependency’s data path, or tracing a known change through that dependency to the consumer endpoint. Scope the check to the input partitions needed by the read. A process heartbeat alone confirms liveness.

For stale or partial context decide whether bounded last-known state is acceptable, an authorized source lookup is available, or the consumer must defer or escalate. Treat absence as authoritative only when coverage is sufficient to establish it. For consequential actions the owning service authorizes the requesting caller for that action on the specific resource at execution. It enforces the expected current version and permitted transition in the same transaction as the write, or by an equivalent conditional write. If the condition fails, re-read and reassess the action. Use a stable operation identity for retry behavior.

## Worked choice and handoff

A reporting team needs p99 source changes visible within 15 minutes and a reproducible daily close. A dispute desk occasionally needs the latest card status. Keep scheduled incrementals if measured source-to-reader freshness meets the dashboard target under representative load. Budget the refresh interval, processing, publication, and reader delay together. Use the scoped card API for occasional lookups if it meets the separate lookup deadline. If the desk later requires sustained joined payment, card, and contact history within five seconds and measured source reads cannot support it, trial a continuously maintained case view. Keep the close cohort and publication cutoff explicit. Expose each live input's progress and a partial/unknown status if a dependency stalls. A freeze or dispute submission still goes through the domain service.

For an approved trial give `data-engineering` the grain, source authority and source positions, event and publication time semantics, permitted late corrections, retention, fallback and reconciliation boundary. Agree on change-to-reader p99, read p99, recovery objectives, deletion behavior, and go/no-go thresholds using representative bursts and failure drills. Include per-input traces, exact published versions, a shadow reconciliation, and a rollback condition in the review record.

Sources for the patterns and tradeoffs. [Streamhouse Working Group definition](https://www.streamhouse.com/definition/), [Databricks medallion design](https://developers.databricks.com/perspectives/what-is-the-medallion-architecture-in-a-modern-data-lakehouse), [Dataflow Model](https://research.google/pubs/the-dataflow-model-a-practical-approach-to-balancing-correctness-latency-and-cost-in-massive-scale-unbounded-out-of-order-data-processing/), [Doximity batch and CDC](https://technology.doximity.com/articles/from-batch-snapshots-to-near-real-time-data), [Uber ingestion and downstream freshness](https://www.uber.com/us/en/blog/from-batch-to-streaming-accelerating-data-freshness-in-ubers-data-lake/).
