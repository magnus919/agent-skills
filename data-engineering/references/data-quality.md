# Data Quality Monitoring

## Quality Dimensions

| Dimension | What it measures | Example violation |
|-----------|-----------------|-------------------|
| **Completeness** | Are all required values present? | Null in a required field |
| **Uniqueness** | Are there duplicate records? | Same primary key appearing twice |
| **Consistency** | Are values coherent across systems? | Customer name differs between CRM and billing |
| **Accuracy** | Do values reflect reality? | Wrong currency code, stale address |
| **Timeliness** | Is data current enough? | Batch pipeline 4 hours behind schedule |
| **Validity** | Do values conform to expected format? | Email address missing `@` |
| **Integrity** | Are referential relationships intact? | Order references a deleted customer |

## Validation Rule Types

| Rule type | What it does | SQL example |
|-----------|-------------|-------------|
| Not null | Field must have a value | `COUNT(*) WHERE email IS NULL` |
| Uniqueness | No duplicate values | `COUNT(*) vs COUNT(DISTINCT id)` |
| Referential integrity | Foreign key exists | `LEFT JOIN WHERE fk IS NULL` |
| Accepted values | Field in allowed set | `WHERE status NOT IN ('active','inactive','pending')` |
| Range check | Value within bounds | `WHERE age < 0 OR age > 150` |
| Freshness | Data is recent enough | `WHERE MAX(updated_at) < NOW() - INTERVAL '1 day'` |
| Row count | Volume in expected range | `ABS(COUNT(*) - historical_avg) / historical_avg > threshold` |
| Distribution | Value distribution hasn't drifted | Compare histogram to historical baseline |

## Anomaly Detection Strategies

| Strategy | What it detects | Best for |
|----------|----------------|----------|
| Fixed threshold | Values outside absolute bounds | Age, price, quantity ranges |
| Statistical (z-score) | Values far from mean | Transaction amounts, latencies |
| Moving average | Trends over time | Daily active users, revenue |
| Seasonality-adjusted | Expected patterns by time | Hourly traffic, weekly sales |
| ML-based | Complex multi-dimensional anomalies | Fraud detection, system health |

## Deduplication Strategies

| Strategy | When to use | SQL pattern |
|----------|-------------|-------------|
| Exact dedup | Exact row duplicates | `DELETE USING ... WHERE ctid < (SELECT MAX(ctid) FROM ...)` |
| Key-based dedup | Same natural key, keep latest | `ROW_NUMBER() OVER (PARTITION BY id ORDER BY updated_at DESC) = 1` |
| Fuzzy dedup | Similar but not identical records | `pg_trgm` similarity, Levenshtein distance, ML matching |
| Merge/consolidate | Multiple records for same entity | Survive best values per field, create golden record |

## Pipeline Health Monitoring

| Signal | What to check | Action on failure |
|--------|---------------|-------------------|
| Pipeline freshness | Last successful run time | Alert if > expected interval * 2 |
| Row counts | Source vs target volume | Investigate if delta > 10% |
| Null rates | % null in critical fields | Alert if above threshold (configurable per field) |
| Duplicate rates | % duplicate keys | Investigate if > 0% on unique fields |
| Latency | Time from source event to target | Alert if exceeds SLA |
| Schema drift | Column count/type changes | Log and alert for review |

## Publication and repair signals

Bind source cut, code version, job, run, input and output identities to a receipt using the [OpenLineage model](https://openlineage.io/docs/spec/object-model/). For direct replication compare corresponding rows as in [DMS validation](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Validating.html). For transformations derive expected outputs independently. State sample coverage and excluded partitions. Reviewed 2026-12-24.

| Signal | Response |
|---|---|
| Age of last reconciled interval exceeds freshness objective | Pipeline owner checks upstream completeness even if the scheduler is green |
| Time to source expiry below estimated catch-up plus recovery margin | On-call preserves the required cut or declares a gap |
| Oldest pending or quarantined record exceeds repair budget | Data owner resolves, documents exclusion or holds publication |
| Unexplained per-sink key, value or disposition mismatch | Stop promotion, inspect lineage and scope downstream repairs |
| Rising cost per accepted unit or time to restore | Compare equivalent partitions for skew, retries and changes in volume |
