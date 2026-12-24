# Evidence and search record

Reviewed 2026-12-24. Targeted technical synthesis for catalog authoring. The [brief](README.md) embeds the primary source register at the claims it supports. Living documentation may change. Recheck adapter/version specifics before shipping examples.

| Question and query trail | Selection and challenge |
|---|---|
| Can a connector guarantee replay? ETL reliability → Glue bookmarks rewind → Kafka external offsets → Spark foreachBatch | Compare three system boundaries. Reject an end-to-end guarantee based on one stage |
| When is extraction complete? AIP pagination zero → Graph delta 410 and batch throttling → S3 duplicate ordering → Redshift manifest mandatory | Select explicit counterexamples to empty-page termination, success by HTTP envelope and file arrival as batch completion |
| Does incremental loading preserve deletes? Airbyte deduped → PostgreSQL slot crash and exported snapshot → Debezium PostgreSQL collision → dbt hard_deletes → dlt lag and Databricks ambiguous merge | Prefer current dbt option over legacy invalidate_hard_deletes. Exclude unrelated connector documentation. Compare against local SQL |
| Where can raw content escape? Arrow incremental CSV frozen → DuckDB rejects csv_line → Glue sensitive data edit actions | Evaluate happy path and rejected records separately. No claim of redaction efficacy |
| What makes repair bounded? Dataflow correctness latency cost → Beam watermark → Airflow partition retry and backfill concurrency → Dagster single run | Distinguish event time and scheduling. Beam and Dataflow share intellectual origins. Treat as model plus implementation |
| How to verify delivery? DMS row validation → OpenLineage run facets → Hightouch destination removed rows → Stripe API idempotency lifetime | Distinguish data movement evidence from correctness and irreversible side effects |

Included first-party specifications, project documentation, original research and direct repo evidence. Excluded pricing, vendor comparisons without reproducible conditions, generic listicles and claims that depend on unobserved deployments. Direct documentation reads supplemented sparse search results for Dagster and Stripe. No private data or production calls. This is a purposive review, not an exhaustive literature census.

## Verification

Claim under test — the patterns in etl-pipeline-design.md lines 47–64 and dbt-patterns.md lines 362–375 suffice for mutable incremental loading. [Script](reproduce.py) adapts identifiers and upsert syntax to SQLite with integer time. Run python3 reproduce.py here. [Transcript](results.txt) records platform, versions and all three trials. Zero variation. Counterexamples disprove general sufficiency, while the complete snapshot control passes. This does not execute dbt compilation, concurrent transactions, real CDC, orchestration, destination APIs or vendor-specific SQL. No throughput claims. Treat connector details as documented behavior pending adapter tests.
