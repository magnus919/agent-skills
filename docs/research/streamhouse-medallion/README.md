# Streamhouse and medallion architecture

Research bundle · December 28, 2026

**Medallion architecture defines how data earns trust and becomes useful. Streamhouse describes an architecture for keeping that useful state current and serving it continuously.** A pipeline can do either, both, or neither. The design starts with what a specific consumer needs to know, how old that information can be, and what happens if a dependency falls behind.

| Read | What it answers |
|---|---|
| [Video orientation](#video-orientation) | What Shelby Fink argues, with timestamps and qualifications |
| [Architecture and methodology](architecture.md) | How to choose a processing model, design the layers, and select storage and serving patterns |
| [Operations and verification](operations.md) | How to diagnose lag, recover, validate a rebuild, and test real connector guarantees |
| [Catalog fit](catalog-fit.md) | Where this expertise fits, how to test discovery, and when a separate tool skill earns its place |
| [Evidence and research log](evidence.md) | Source quality, search coverage, real deployments, conflicts, and open questions |
| [Local counterexamples](verify_invariants.py) | Reproduce three correctness traps with Python 3.10+ and SQLite 3.24.0+ |
| [Follow-up qualification](qualification.md) | Check existing catalog coverage, walk a dispute case, and reproduce row-level Delta Lake behavior |
| [Implementation plan](implementation-plan.md) | Sequence and verify the two proposed catalog references |
| [Client pilot](client-pilot.md) | Paired discovery and behavior probes, reviewer evidence, and rollback checks |

## Video orientation

Shelby Fink's IBM Technology video, published December 27, 2026, uses a fraud-support conversation to show how an agent can respond immediately while seeing an overnight view of a customer's account. These are notes from the actual English YouTube transcript. The fraud story is illustrative. [Original video](https://www.youtube.com/watch?v=AM5A4yig7UY)

| Video | What to carry forward |
|---|---|
| [0:42](https://www.youtube.com/watch?v=AM5A4yig7UY&t=42s) | An interactive decision can have a much shorter deadline than a report. Determine that deadline per action and field. |
| [1:27](https://www.youtube.com/watch?v=AM5A4yig7UY&t=87s) | Bronze preserves source data, Silver standardizes and enriches it, and Gold serves a business use. |
| [2:13](https://www.youtube.com/watch?v=AM5A4yig7UY&t=133s) | Independent schedules can stack waiting time. Incremental processing can also run on a schedule, and continuous processing still has queues, state, commit, and visibility delays. |
| [3:18](https://www.youtube.com/watch?v=AM5A4yig7UY&t=198s) | The disputed charge, card status, and account history can each be fresh through a different point. A single response timestamp can hide that difference. |
| [4:30](https://www.youtube.com/watch?v=AM5A4yig7UY&t=270s) | Refinement and execution cadence are independent decisions. This is the most useful part of the video's framing. |
| [5:20](https://www.youtube.com/watch?v=AM5A4yig7UY&t=320s) | Capture, transport, transform, govern, and serve. For each, document its owner, replay boundary, visibility guarantee, and failure response. Transport ordering has a defined scope, such as a broker partition. |
| [6:08](https://www.youtube.com/watch?v=AM5A4yig7UY&t=368s) | Changes can propagate through refined layers incrementally. One event can update a current view, revise an earlier result, or wait for another input before publication. |
| [6:51](https://www.youtube.com/watch?v=AM5A4yig7UY&t=411s) | A fresh view helps route a dispute. A consequential write still needs current authorization, an authoritative precondition, and retry-safe execution. |

## Findings

1. **Treat quality, cadence, and access path as independent design decisions. High confidence.** Batch, triggered incrementals, micro-batches, and continuous processing can all support medallion layers. A single data product can have an event feed, a keyed current view, and a historical table, with explicit reconciliation among them. Netflix's incremental Iceberg workflows and Uber's continuous ingestion illustrate different points on that spectrum. [Databricks medallion guide](https://developers.databricks.com/perspectives/what-is-the-medallion-architecture-in-a-modern-data-lakehouse), [Netflix incremental processing](https://netflixtechblog.com/incremental-processing-using-netflix-maestro-and-apache-iceberg-b8ba072ddeeb), [Uber IngestionNext](https://www.uber.com/us/en/blog/from-batch-to-streaming-accelerating-data-freshness-in-ubers-data-lake/)
2. **Measure freshness at the reader that makes the decision. High confidence.** End-to-end freshness depends on input progress, event-time policy, processing, sink publication, and reader refresh. Uber reports minutes-level raw lake visibility while identifying downstream transformation and analytics as a remaining bottleneck. [Dataflow Model](https://research.google/pubs/the-dataflow-model-a-practical-approach-to-balancing-correctness-latency-and-cost-in-massive-scale-unbounded-out-of-order-data-processing/), [Uber IngestionNext](https://www.uber.com/us/en/blog/from-batch-to-streaming-accelerating-data-freshness-in-ubers-data-lake/)
3. **Describe delivery guarantees across a named boundary. High confidence.** Durable processor state, an atomic commit to one table, and a retry-safe external action are separate guarantees. Format support and connector support also differ. Even a stream over an Iceberg table can expose only append snapshots in a particular connector, which matters as soon as Silver has updates or deletes. [Kafka design](https://kafka.apache.org/design/), [Flink stateful processing](https://nightlies.apache.org/flink/flink-docs-stable/docs/concepts/stateful-stream-processing/), [Iceberg Spark streaming](https://iceberg.apache.org/docs/latest/spark-structured-streaming/)
4. **Use Streamhouse as a discovery term and a design hypothesis. High confidence in the definition, medium confidence in its usefulness for catalog routing.** Five infrastructure vendors published an open definition in September 2026, emphasizing continuous current state, production service levels, and working with distributed sources. Their announced GitHub definition was still marked as forthcoming on the public page. The building blocks predate the name, and the materials reviewed establish no shared conformance test or latency guarantee. [Working group definition](https://www.streamhouse.com/definition/), [Announcement](https://www.streamhouse.com/announcement/), [Independent trade reporting](https://diginomica.com/confluent-tells-buyers-use-ai-budgets-fix-data-estates-and-backs-open-streamhouse-category)
5. **Extend existing methodology owners first. Medium confidence.** The current catalog already covers lakehouse selection, data products, CDC, incremental processing, and recovery. It has room for deeper guidance on stateful stream semantics, reader-visible contracts, and live plus historical publication. Catalog routing and new tool skills remain decisions for review. [Catalog assessment](catalog-fit.md)

The evidence supports architecture and operational reasoning. Product behavior is documentation-backed and version-sensitive. Production outcomes are attributed to their operators. The local experiment checks specific invariants with synthetic inputs. No distributed stack was deployed or benchmarked.

## Reading sequence

Start with the video's segments at 4:30 and 6:08, then read the architecture guide through the worked fraud example. Read the Dataflow Model next for the underlying choices about correctness, latency, and cost. Compare Netflix's incremental workflow with Uber's streaming ingestion and its remaining downstream delay. Finish by running the local counterexamples and applying the operations matrix to a candidate path of your own. [Video at 4:30](https://www.youtube.com/watch?v=AM5A4yig7UY&t=270s), [Dataflow Model](https://research.google/pubs/the-dataflow-model-a-practical-approach-to-balancing-correctness-latency-and-cost-in-massive-scale-unbounded-out-of-order-data-processing/), [Netflix workflow](https://netflixtechblog.com/incremental-processing-using-netflix-maestro-and-apache-iceberg-b8ba072ddeeb), [Uber ingestion](https://www.uber.com/us/en/blog/from-batch-to-streaming-accelerating-data-freshness-in-ubers-data-lake/)
