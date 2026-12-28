---
name: data-engineering
description: Design and operate data infrastructure — database operations (vector,
  relational, graph, time-series), ETL/ELT pipeline design (dbt patterns, incremental
  loading, ingestion, CDC, backfills, reverse ETL), SQL analytical patterns, data quality monitoring, schema migration, and
  storage infrastructure management, including model-assisted transformation contracts,
  deterministic acceptance, bounded retries, and sink reconciliation. Do not use for statistical analysis or ML model
  development.
license: MIT
metadata:
  tags: data-engineering, etl, dbt, sql, database, graph-db, time-series, vector-db,
    migration, data-quality, storage, influxdb, neo4j
  source_repo: https://github.com/magnus919/hermes-profiles
---

# Data Engineering Methodology

Data engineering is the operational backbone of data-driven systems. This methodology covers running, maintaining, and evolving data infrastructure — from relational databases and vector stores to graph databases, time-series stores, and the transformation pipelines that move data between them.

When a working join changes the intended population or grain, send disputed bindings, source profiles and example rows to `ontology-engineering` for semantic review. Keep physical transformation, replay and publication here. Test the reviewed mapping against independent answers.

When a model proposes data transformations, load [the AI boundary workflow](references/ai-transformation-boundaries.md)
and use [the companion record](templates/ai-stage-contract.md).

For staged transformations, assign independent checks and failure actions per boundary. See [semantic validation matrix](templates/semantic-validation-matrix.md).

## Pipeline workflow

For workload-level choices about which consumers need live or historical views and how to serve them, start with `data-architect`. Once the consumer and serving contracts are chosen, use this workflow to design and verify the pipeline.

Confirm the target, scope, and rollback path before acting. Read-only discovery may proceed without confirmation.
Publication changes external state. Require explicit authorization for destructive work.

1. State the intended grain, current state versus history, allowed landing zones, freshness budget and independent source of truth. Start with [pipeline design](references/etl-pipeline-design.md).
2. For mutable data or replay, read [incremental loading and CDC](references/incremental-and-cdc.md). Separate durable capture from the last consumer-visible version.
3. Finish a design with a failure test and recovery owner. For execution, report reconciled scope and remaining exceptions. Hold publication on gaps, uncertain writes or missing independent evidence.

### ETL resources

| Need | Read and adapt |
|---|---|
| API, file or database ingestion | [Extraction](references/source-extraction.md), [source contract](templates/source-contract.md), [batch inventory](templates/batch-manifest.json) |
| Restricted or irregular records | [Pre-load transformations](references/preload-transforms.md) |
| Crash, late data or backfill | [Recovery](references/orchestration-and-recovery.md), [repair plan](templates/replay-plan.md), [run receipt](templates/run-receipt.json) |
| Continuous pipelines with event-time joins, changelog readers, or stale streaming views | [Stateful streaming](references/stateful-stream-processing.md). Use the recovery row for scheduled backfills that do not involve continuous serving. |
| Gold or another consumer view is stale despite green checkpoints or advancing offsets | [Stateful streaming](references/stateful-stream-processing.md) for the mutation-read, sink commit, and active reader snapshot checks |
| Reverse ETL | [Delivery](references/reverse-etl.md), [destination contract](templates/destination-contract.md) |
| End-to-end practice | [Settlement exercise](references/settlement-recovery.md) |

From the skill root use Python 3.10+ for optional offline comparisons.

```sh
python3 scripts/check_manifest.py expected.json observed.json
python3 scripts/reconcile_batch.py expected.jsonl observed.jsonl
```

Use trusted regular files in a controlled local directory. Pin immutable input versions and stable paths outside the checker. File metadata checks cannot guarantee a consistent snapshot of live, mutable paths. Supply independent local UTF-8 files up to 4 MiB and 10,000 objects or lines each. Require a nonempty authoritative control roster. Require nonempty printable string labels without surrounding whitespace (Python isprintable and strip). For opaque identifiers outside this domain, apply the same reversible encoding to the entire field on both sides before comparison. Never trim or normalize distinct keys together. Use exactly the fields in the inventory or exercise. Inventory context must match. Use unique object names, integer byte and record counts, lowercase SHA-256 metadata. Compare declared values only. Verify actual file integrity separately. For JSONL use unique expected (scope, record, line) strings, accepted/excluded/quarantined/pending dispositions, uppercase three-letter currency and signed integer minor units. Limit integers to 38 digits. Require one disposition across all lines of each scoped record. A changed tuple counts as missing and extra. Split larger scopes by stable identity with independent partition coverage.

Read JSON status and difference counts. Exit 0 means match, 1 discrepancy, 2 invalid evidence or usage (including JSON help). Check status as well as exit code. Hold on errors. A match does not certify provenance, semantic correctness or permission to publish.

## When not to use

Route isolated value repair to `data-cleaning`, logical schema design to `data-architect` and statistical inference to `data-scientist`. Keep scheduled transformations and recovery here.

## The Data Engineer's Domain

| You own | You don't own |
|---------|--------------|
| Database operations — schema management, indexing, backup/recovery, migration across relational, vector, graph, and time-series stores | Data modeling and schema design — that's the data architect |
| Data transformation pipelines — dbt models, ETL/ELT patterns, incremental loading, incremental strategies | Statistical analysis and experiments — that's the data scientist |
| Analytical SQL — window functions, CTEs, query optimization, execution plan analysis, star schema queries | Training infrastructure and model deployment — that's the ML engineer |
| Graph database operations — Neo4j data modeling, Cypher queries, graph algorithms, import/export | Application-level data access patterns — that's the developer |
| Time-series database operations — InfluxDB schema design, downsampling, retention policies, Telegraf | Infrastructure provisioning — that's the platform engineer |
| Data quality monitoring — integrity checks, deduplication, anomaly detection, freshness validation | Visual dashboard design — that's the analyst / product-design-and-ux |
| Storage infrastructure — capacity planning, performance tuning, archival strategies | 

## Valkey and Redis decisions

For in-memory event pipelines, vector/search indexes, compatibility and sink reconciliation, read [the focused guide](references/in-memory-pipelines-and-indexes.md). For open-source-oriented choices, prefer Valkey's BSD licensing and community governance; preserve explicit engine requirements and verify version-specific compatibility. Redis's AGPL option does not erase licensing or trust preferences, and this guidance makes no claim about business-community preference.

## Reference Files

| Reference | When to load |
|-----------|-------------|
| `references/sql-analytical-patterns.md` | Writing analytical SQL — window functions, CTEs, execution plan reading, star schema queries, engine-specific optimization (PostgreSQL, DuckDB, ClickHouse, BigQuery, Snowflake) |
| `references/dbt-patterns.md` | Designing data transformation pipelines with dbt — project structure, modeling layers (staging/intermediate/facts/dimensions), materializations, tests, snapshots, Jinja macros, CI/CD, dbt Mesh |
| `references/warehouse-analytics-context.md` | Publishing discoverable warehouse context or choosing how an analytics agent should execute a governed metric, recurring query, or exploratory analysis |
| `references/etl-pipeline-design.md` | Building reliable data pipelines — extraction strategies (full, incremental, CDC), transformation layers, validation gates, error handling, idempotency |
| `references/data-quality.md` | Monitoring data integrity — quality dimensions, validation rule types, anomaly detection, deduplication strategies, pipeline health signals |
| `references/graph-databases.md` | Working with graph databases — Neo4j data modeling, Cypher query patterns (traversal, aggregation, pathfinding), import strategies, graph algorithms, pipeline integration |
| `references/time-series-databases.md` | Working with time-series databases — InfluxDB data model (measurements, tags, fields), schema design (cardinality), downsampling, retention, Telegraf ingest, comparison with TimescaleDB/QuestDB/Prometheus |
| `references/vector-db-operations.md` | Managing vector databases — Milvus, Qdrant, Chroma — index types, collection lifecycle, dimension migrations, backup strategies |
| `references/database-migrations.md` | Schema evolution — zero-downtime migration patterns, rollback planning, versioned schemas, test-first migrations |
| `references/backup-and-recovery.md` | Backup strategies per data store type, RPO/RTO planning, WAL archiving, snapshot management, recovery plan template |
| `references/ai-transformation-boundaries.md` | Defining acceptance, retry, cost, and publication boundaries for model-assisted transformations |

## Related Skills

- [postgres](../postgres/SKILL.md) — operating a PostgreSQL server itself: configuration review, index and query-plan diagnosis, vacuum/bloat management, WAL archiving and point-in-time recovery, replication and failover, upgrades. This skill owns the engine-specific runbooks; data-engineering owns the engine-neutral methodology.
- [supabase](../supabase/SKILL.md) — Supabase platform operations: migrations, RLS, Auth, Storage, Functions, and self-hosting. To measure an agent's Supabase task competence, use its [agent evals harness reference](../supabase/references/agent-evals.md).

## Core Principles

**Data without integrity is noise** — No pipeline, model, or dashboard is worth more than the quality of the data feeding it. Validate at every boundary.

**Design for operability** — Every database, pipeline, and store needs monitoring, backup, and recovery procedures defined before it goes to production. If you can't detect failure, you can't recover from it.

**Idempotency is a requirement** — Every pipeline should produce the same result whether it runs once or twice. Duplicate handling is not optional.

**Schema changes are code changes** — Every migration needs review, testing, and a rollback plan. Schema drift is technical debt with compounding interest.

**Know your storage characteristics** — Access patterns, retention requirements, growth rates, and consistency guarantees determine the right storage architecture. Choose based on data, not familiarity.
