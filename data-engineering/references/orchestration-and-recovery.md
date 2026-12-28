# Orchestrating a repair

Use this guide for scheduled jobs and bounded batch repairs. For a continuously served view with stalled dependencies or a stale reader while checkpoints advance, add [Stateful streaming](stateful-stream-processing.md) to locate the failing boundary.

Set the unit of work to a reproducible partition. Bind logical interval and timezone, tenant, input versions, mapping and validator to a run. Attempts share this identity. An input correction gets a new version. Trace dependencies in both directions. A Monday correction affects trailing seven-day sums ending Monday through Sunday. Cumulative balances may fan out farther.

Use a scheduled script when one writer, a durable ledger, retries and monitoring suffice. In [Airflow](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html) use pinned interval inputs and budget [backfill concurrency](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/backfill.html) alongside live runs. In [Dagster](https://docs.dagster.io/guides/build/partitions-and-backfills/backfilling-data) group adjacent partitions when reduced startup outweighs larger retry scope. In a stream, distinguish a [Beam event-time watermark](https://beam.apache.org/documentation/basics/) from durable offsets. Decide when results become provisional, how late corrections replace prior aggregates and who repairs data after state eviction.

## Crash drill

| Durable evidence | Recovery |
|---|---|
| Capture incomplete | Reopen the pinned source at the last durable page. Recheck retention and duplicate events |
| Input captured, apply missing | Replay the staged version with the same operation ID. If re-computation is nondeterministic use accepted artifacts |
| Commit attempted, response lost | Query the sink for that operation and compare actual values. Hold unknown irreversible effects |
| One of several sinks committed | Record separate receipts. Retry only missing effects, keep downstream dependencies on hold |
| Candidate validated | Compare active predecessor and writer generation atomically at promotion. Reject stale writers even if their lease once was valid |
| Version switched, receipt lost | Read the active pointer, repair evidence and skip duplicate effects. If already superseded, inspect history before acting |

When possible, commit the position and output together. Otherwise require durable staging, idempotent apply and independent sink verification. [Kafka](https://kafka.apache.org/41/design/design/) describes external coordination. [Spark foreachBatch](https://spark.apache.org/docs/latest/streaming/apis-on-dataframes-and-datasets.html) can repeat writes. [Glue rewind](https://docs.aws.amazon.com/en_en/glue/latest/dg/monitor-continuations.html) leaves prior output in place. Verify installed behavior. Sources reviewed 2026-12-24.

Dry-run the expanded repair, dependencies, estimated bytes and concurrency against capacity. Keep repair offsets independent. Canary one partition and inject a crash after commit. Bound retries by total elapsed budget. Stop on mismatch or exhausted retention. Close only with active version, restored dependents, exception ownership and tested reversal recorded.
