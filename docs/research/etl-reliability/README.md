# How to make ETL recoverable

Research brief · 2026-12-24 · catalog 091706c5465ba03cbf75743474ec1609945c7f95

**Extend data-engineering around a single question. After any interruption, what proves which source changes reached which consumers?** Keep the answer usable for a nightly CSV as well as a continuous replication stream. Start with the corrected incremental examples, then teach the extraction, transformation and delivery decisions that make those examples valid. See the [implementation plan](implementation-plan.md) and [research log](research-log.md).

## What changes the recommendation

| Finding | Confidence | Evidence and limit |
|---|---|---|
| Both published timestamp examples need repair together | High | [Pipeline SQL](../../../data-engineering/references/etl-pipeline-design.md#watermark-pattern), [dbt example](../../../data-engineering/references/dbt-patterns.md#5-dbt-materializations), [local observations](results.txt). SQL semantics only |
| Source resumption, durable capture and publication need distinct evidence | High | PostgreSQL, Glue, Kafka and Spark document different failure boundaries below |
| Transform placement follows permissible data movement and replay needs | High for the design principle | Arrow, Glue and DuckDB show where inference and raw rejects surface. Actual permitted destinations depend on local policy |
| A scheduler can bound replay work but cannot verify business correctness | High | Airflow and Dagster define scheduling units. The existing validation matrix defines business checks |
| A compact set of templates and offline checks should improve agent outputs | Moderate | Design proposal. Requires comparative evaluation before claiming improvement |

### Local counterexamples

Run [reproduce.py](reproduce.py) with Python 3 from this directory. Three fresh in-memory SQLite trials gave identical outcomes. An existing empty target returned no records because MAX was null. With key 2 at time 10 already loaded, the next visible rows were (key,time) = (1,10), (3,9), (4,5), (5,11). Strict greater-than returned only 5. A tuple cursor also returned only 5. An inclusive two-unit overlap recovered 1 and 3 but missed 4. Tuple pagination still works within a stable ordered snapshot. Across snapshots, newly visible lower tuples invalidate the premise.

Replaying every remaining source row through an upsert left a removed key behind. An older update then replaced a newer value. A complete rebuild with a strict per-key version guard survived duplicate and stale input under the fixture's unique-version assumption. Finally, swapping two amounts preserved all keys, four rows and 130 total units. Line-level comparison caught it. These are counterexamples to unconditional use, not a measurement of how frequently failures occur. dbt may skip the incremental branch on first creation. An already materialized empty table is the relevant edge case.

## 1. Choose the observation contract before the connector

For each source write down the required output grain, whether every transition matters, the strongest available ordering guarantee and how long recovery remains possible. A daily current-state snapshot cannot recover a record created and removed between observations. If history is mandatory and no history exists, report that gap.

| Source | Acquisition and restart | Failure that changes the plan |
|---|---|---|
| Files | Freeze producer batch ID, required object versions, sizes, checksums and completion marker. Deduplicate notifications by object version. Verify actual inventory against expected membership before loading | [S3 notifications](https://docs.aws.amazon.com/AmazonS3/latest/userguide/notification-how-to-event-types-and-destinations.html) can repeat or reorder. [Redshift manifests](https://docs.aws.amazon.com/redshift/latest/dg/loading-data-files-using-manifest.html) make missing-file failure optional by default. A manifest built from an incomplete listing proves little |
| Paged API | Bind query, tenant and projection to the opaque continuation. Persist page contents before advancing. Bound repeated tokens, elapsed time and retries. Protect links as sensitive state | [AIP-158](https://google.aip.dev/158) permits empty nonterminal pages. [Graph delta](https://learn.microsoft.com/en-us/graph/delta-query-overview) can require a fresh sync after 410. Keep the prior published version until replacement reconciles. [Graph throttling](https://learn.microsoft.com/en-us/graph/throttling) requires inspecting individual batch outcomes and observing retry delays |
| Mutable SQL | Prefer a commit-ordered feed. Otherwise freeze a consistent view and high bound, page deterministically, define null handling and replay overlap with keyed deduplication. Periodically compare a full authoritative scope | A lookback needs a supported bound on visibility delay and backdating. Inspect [dlt cursor behavior](https://dlthub.com/docs/general-usage/incremental/cursor) before relying on built-in deduplication with lag. Use a full comparison or deletion feed for disappearance |
| CDC | Bind an initial snapshot to a log position. Keep offsets per stream partition, transaction boundaries and operation order. Persist source identity and schema revision. Apply deletes and key changes explicitly | [PostgreSQL logical decoding](https://www.postgresql.org/docs/current/logicaldecoding-explanation.html) exports a consistent starting point and can resend after a crash. [Debezium PostgreSQL](https://debezium.io/documentation/reference/stable/connectors/postgresql.html) handles snapshot/stream collisions within a window. Verify connector behavior before implementing a second resolver |

For CDC, distinguish a source delete from a subsequent compaction tombstone. Preserve deletion version evidence long enough to reject stale replay. Test primary key changes as removal of old identity plus creation of new identity. Monitor oldest recoverable position, backlog growth and storage pressure. If the next required position is gone, freeze publication, rebuild current state from an aligned snapshot and disclose any irrecoverable history. [Airbyte deduped sync](https://docs.airbyte.com/platform/using-airbyte/core-concepts/sync-modes/incremental-append-deduped) depends on source delete signals. [dbt snapshot delete policies](https://docs.getdbt.com/reference/resource-configs/hard-deletes) govern observed disappearance. Neither makes absence from a filtered delta a deletion.

## 2. Put classical ETL on equal footing with ELT

Use pre-load transformation when raw fields cannot enter the destination, when a legacy loader requires a rigid record layout, or when parsing must occur close to the source. Prefer warehouse transformations when approved raw retention enables reproducible remodeling and local joins. A hybrid can strip restricted fields upstream, land an immutable permitted projection, then model in SQL. Compare bytes moved, repeated scans, recovery time, ownership and audit requirements. Measure on representative worst-case partitions before choosing distributed compute.

**Worked example — partner settlement file.** A daily file has a trailer amount, leading-zero account codes, local timestamps, quoted multiline text and a prohibited free-text field. Require the expected file set and producer totals by currency. Parse logical records with an explicit dialect and encoding. Keep codes as strings. Parse amounts as fixed decimal with a declared rounding rule. Reject ambiguous local times without an agreed offset rule. Resolve customer identity against a pinned effective-dated lookup. Quarantine missing or multiple matches. Project approved columns before any warehouse write, including error paths. Keep only a permitted source locator and reason code in operational logs. If raw replay is forbidden, record the need for producer reissue.

[Arrow's streaming CSV reader](https://arrow.apache.org/docs/python/csv.html) freezes inferred types after its initial block. [DuckDB rejects](https://duckdb.org/docs/1.4/data/csv/reading_faulty_csv_files) can include the original line and multiple errors per record. Count distinct rejected records, protect the reject store and test with synthetic sensitive markers. [Glue detection actions](https://docs.aws.amazon.com/glue/latest/dg/detect-PII.html) offer redaction options. Test false negatives independently and prefer explicit projection for known exclusions.

For the settlement run, account for every input record exactly once among accepted, excluded, quarantined and pending at the input grain. Independently derive expected posting lines at output grain. A required unsettled amount blocks publication even if the reject rate is tiny. Test a corrected file as a new version. Reuse [semantic checks](../../../data-engineering/templates/semantic-validation-matrix.md) for multiplicities and signed values. Send parsing repair choices to data-cleaning and disputed business meaning to ontology-engineering.

## 3. Make the crash boundary explicit

A source cursor describes progress through a source. An event-time watermark estimates temporal completeness. A published partition version identifies what consumers can read. Keep these separate. The [Dataflow paper](https://research.google/pubs/the-dataflow-model-a-practical-approach-to-balancing-correctness-latency-and-cost-in-massive-scale-unbounded-out-of-order-data-processing/) and [Beam model](https://beam.apache.org/documentation/basics/) motivate explicit windows, late triggers, accumulation and cost choices. Define who issues corrections after state expires.

| Last durable evidence | Safe next action |
|---|---|
| Request sent, response uncertain | Look up the operation or replay under a verified idempotency guarantee. Otherwise hold for reconciliation |
| Page staged with verified receipt | Resume from the recorded continuation only if retained data can reconstruct all outstanding effects |
| Some sink writes committed | Compare the operation ledger to destination state per sink. Retry only missing effects. A failed second sink need not invalidate a confirmed first one |
| Candidate reconciled | Conditionally promote the version against the expected predecessor. Reject stale writers. Record the consumer-visible version |
| Publication succeeded, acknowledgement lost | Read the active version and repair the receipt before resubmitting. For external actions establish compensation separately |

When transactions span the output and checkpoint, commit together. Otherwise prefer immutable staging plus a durable ledger and idempotent application. [Kafka's design](https://kafka.apache.org/41/design/design/) explains the external sink boundary. [Spark foreachBatch](https://spark.apache.org/docs/latest/streaming/apis-on-dataframes-and-datasets.html) defaults to at-least-once writes. [Glue bookmark rewind](https://docs.aws.amazon.com/en_en/glue/latest/dg/monitor-continuations.html) leaves targets intact. These are distinct mechanisms with a common recovery obligation.

For a current-state merge, reject null identity, reduce competing updates by authoritative source order, reject equal-version conflicting payloads and guard against stale writes. Retain all ordered transitions when history is required. [Databricks MERGE](https://docs.databricks.com/aws/en/sql/language-manual/delta-merge-into) documents ambiguous matches. [dbt incremental models](https://docs.getdbt.com/docs/build/incremental-models) warn about null key components. For replacement, validate a candidate first, verify engine-specific atomic visibility and keep a tested rollback version. Do not assume two separate truncate/insert statements provide that guarantee.

## 4. Schedule by the unit that can be repaired

Choose an interval and timezone, freeze input and code versions, map dependencies and identify downstream windows affected by corrections. A corrected Monday sale feeds Monday through Sunday in a trailing seven-day sum. A cumulative balance may require every subsequent partition until a trusted checkpoint. Dry-run the expanded range and estimated resource cost. Separate repair progress from the live cursor. Serialize overlapping writes or use conditional promotion, cap fan-out to the weakest dependency, canary one partition and stop on disagreement.

[Airflow task practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html) favor repeatable interval-specific inputs. Its [backfill concurrency](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/backfill.html) is independent of normal DAG concurrency. [Dagster](https://docs.dagster.io/guides/build/partitions-and-backfills/backfilling-data) can group partitions into one run. Grouping can save setup costs while increasing retry scope. A small scheduled script is sufficient when a durable run ledger, exclusion of concurrent writers, alerting and recovery are demonstrable.

Attach job/run and input/output identities using the [OpenLineage model](https://openlineage.io/docs/spec/object-model/). Track last reconciled interval, age of oldest pending work, expected versus actual key and value differences, quarantine age, source retention headroom, cost per accepted unit and time to restore. [DMS validation](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Validating.html) illustrates row comparison for replication. For transformed outputs use an independent expected projection. If comparison is sampled, state coverage and exclusions. A successful scheduler exit alone says nothing about missing upstream files.

## 5. Treat reverse ETL as delivery to a consumer

Example — a customer falls out of a CRM audience. First establish whether the audience shrank legitimately, consent changed, the upstream model failed or a filter changed. Freeze unusual removals. Specify membership removal, field clearing, suppression and record deletion separately. Check tenant plus destination identity, field ownership, null versus omitted values, current consent before replay, and precedence over manual edits. Never replay withdrawn consent from a historical snapshot.

[Hightouch's AlloyDB destination](https://docs.hightouch.com/destinations/alloydb) illustrates connector-specific matching and optional removal. [Stripe API v1](https://docs.stripe.com/api/idempotent_requests) illustrates expiry of request deduplication. These examples establish why each destination needs a contract. They do not specify CRM behavior. Keep a per-item receipt, recheck uncertain effects, and separate retryable limits from invalid payloads. Stop when the destination cannot prove the outcome of an irreversible action. Rolling back a table cannot retract a sent communication.

## What would change the design?

A complete small authoritative snapshot with cheap atomic replacement can eliminate most cursor machinery. A source with immutable commit-ordered changes can eliminate timestamp overlap. A sink lacking readback, durable idempotency or transactional coordination may require manual resolution. Workload volume, actual adapters, access policy, lateness distribution and recovery objectives remain unknown. No universal lookback, retry count or vendor ranking follows from this review.
