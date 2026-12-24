# ETL/ELT Pipeline Design

## ETL vs ELT

| Approach | Transform location | When to use | Tools |
|----------|-------------------|-------------|-------|
| ETL (Extract, Transform, Load) | Staging server before load | Strict schema enforcement, legacy systems | Custom scripts, Spark, Python |
| ELT (Extract, Load, Transform) | Target database after load | Cloud data warehouses, modern stacks | dbt, BigQuery, Snowflake |

Choose ETL if restricted fields must stay upstream or the loader requires a strict layout. Choose ELT when approved retention permits repeatable warehouse joins. Combine them by projecting permitted fields before landing and modeling downstream. Compare bytes transferred, scan costs, peak memory and time to restore on a representative heavy partition. Choose batch versus streaming separately. Latencies below are illustrative.

## Pipeline Architecture Patterns

| Pattern | Latency | Complexity | Best for |
|---------|---------|------------|----------|
| Batch (scheduled) | Hours/days | Low | Reporting, BI, historical analysis |
| Micro-batch (frequent) | Minutes | Medium | Near-real-time dashboards, ML features |
| Streaming (continuous) | Seconds | High | Real-time alerts, fraud detection, monitoring |
| Lambda (batch + streaming) | Mixed | High | Systems needing both real-time and historical |
| Delta (unified batch/stream) | Mixed | Medium | Lakehouse architectures (Delta Lake, Iceberg) |

## Extraction Strategies

| Strategy | Mechanism | Freshness | Load on source |
|----------|-----------|-----------|----------------|
| Full refresh | `SELECT * FROM source` | Per schedule | High — reads everything |
| Incremental (watermark) | `bounded replay + keyed apply` | Minutes | Low — only new/changed rows |
| CDC (change data capture) | Binlog/WAL replication | Real-time | Budget snapshot and retained log |
| Snapshot diff | Compare periodic snapshots | Hours | Medium — stores full snapshots |
| API polling | Paginated API calls | Configurable | Varies — respects rate limits |

## Transformation Layers (dbt-style)

```
Raw (source) → Staging → Intermediate → Marts (facts/dimensions)
```

| Layer | Purpose | Materialization | Idempotent |
|-------|---------|-----------------|------------|
| **Staging** | Clean, type, rename, deduplicate source data | View or ephemeral | Yes — always full-refresh safe |
| **Intermediate** | Business logic, joins, aggregations, pivots | Ephemeral or table | Yes — recomputable from staging |
| **Facts** | Measurable business events | Table or incremental | Yes — idempotent merge/upsert |
| **Dimensions** | Descriptive business entities | Table or slowly-changing | Yes — SCD Type 2 tracked |

## Incremental Load Patterns

Use the incremental and CDC guide for checkpoints and deletions. Strict greater-than is safe only with immutable append-only rows, a non-null strictly increasing visibility sequence and a fully committed prior prefix. Bootstrap explicitly. MAX on an empty target is null.

For a small complete dimension build a separate candidate from a frozen inventory. Verify keys, values and exception totals before switching the active version conditionally against its expected predecessor. Keep the old version for reversal. Check engine transaction and reader visibility semantics before relying on truncate and reload.

## PostgreSQL 19 COPY and conversion evidence

Use a staging relation, an immutable input file identifier, and source row
identifiers when imports tolerate conversion errors. `COPY FROM` with
`ON_ERROR set_null` can substitute nulls for failing text or CSV conversions.
Require a batch-level threshold, retain affected row evidence, and keep real
input nulls distinguishable from replacements. For a durable row-level
audit, first load raw values as text and classify them before the typed
transform. Enforce the conversion threshold before publishing staged rows.
PostgreSQL's `REJECT_LIMIT` applies only to `ON_ERROR ignore`, which skips
rejected rows. When using direct conversion with `set_null`, capture the
COPY notices and use verbose reporting for input line and column evidence
where appropriate.
Reconcile expected, substituted, rejected, and published records, including
the case where the substituted value violates a target constraint.

PostgreSQL 19 can export JSON via `COPY TO` and can export a partitioned
table directly. Verify the requested JSON output shape, row counts per
partition, and consumer parsing. Add an explicit ORDER BY in a query-form
export when consumers need deterministic ordering. On older versions,
retain the compatible query-form export and serialization path.

Source [PostgreSQL COPY](https://www.postgresql.org/docs/19/sql-copy.html).

## Validation Gates

Every pipeline stage should validate:

| Gate | What it catches | Implementation |
|------|-----------------|----------------|
| Schema validation | Column count, type mismatch | Compare source schema to expected |
| Null check | Required field missing | `HAVING COUNT(*) > COUNT(col)` |
| Row count | Missing data, truncation | Compare source row count to target row count |
| Uniqueness | Duplicate records | `COUNT(*) vs COUNT(DISTINCT pk)` |
| Freshness | Stale data pipeline | Timestamp threshold check |
| Distribution | Data quality drift | Min/max/avg comparison to historical |

## Error Handling

| Error type | Strategy | Example |
|------------|----------|---------|
| Transient (network, timeout) | Retry with exponential backoff | 3 retries, 30s/60s/120s intervals |
| Data quality (null key, type error) | Reject to dead letter queue, alert | Record safe locators, enforce reject budget |
| Schema drift (new column) | Alert, optionally adapt | Hold incompatible changes for review |
| Catastrophic (source down) | Halt pipeline, alert, wait for manual recovery | Preserve pipeline state for resume |
