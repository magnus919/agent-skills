# Recoverable incremental loading

Use [Stateful streaming](stateful-stream-processing.md) when a continuous pipeline needs event-time corrections or a downstream reader must consume its changelog. For a bounded backfill, use the source contract here and [Recovery](orchestration-and-recovery.md).

## Select a source guarantee

- For a small authoritative current-state set, replace a validated snapshot. Infer absence only within its complete tenant and filter scope. Snapshots cannot reconstruct transient changes between polls.
- Use timestamp polling only if every relevant insert and update reliably stamps the cursor, including corrections, and explicit deletes are independently captured. Otherwise require a complete comparison or change feed. For timestamps, pin a consistent upper cut H, scan inclusively from the previous completed cut minus overlap to H. Page within that frozen view by (timestamp, stable key). Route nulls separately. Size overlap from maximum commit delay, clock skew and allowed backdating. If unbounded, disclose residual gaps and repair by full comparison or change feed. Newly visible lower tuples defeat pagination across changing snapshots.
- For every transition, require ordered change history. Store transaction identity, event index, operation, before/after key, schema and source epoch with offsets per partition. Never compare unrelated partition offsets. Buffer cross-partition transactions until both the commit signal and every expected distinct transaction event have arrived. Verify transaction membership and per-partition counts or contiguous ranges against independent commit metadata. A marker may arrive first. Require a gap-free committed prefix before exposing results. Apply complete transactions in authoritative source commit order, then event order within each transaction. Hold later completed transactions behind earlier gaps. Require a baseline for partial images. If the source lacks global order, limit guarantees to independently ordered domains or stop when cross-domain order matters. Hold on gaps or unverifiable completeness when atomic visibility is required.

## Bootstrap and resume

Bind snapshot and stream position through a documented connector handoff. Stage buffered changes while scanning. Resolve collisions by source version or the connector's snapshot window. Reconcile before cutover. A crash can replay committed changes. Keep a durable unique event ledger for history. For current state, fold partial updates in order before compacting to the final full image.

Track retained log floor, oldest required offset, backlog age and storage pressure. If required history expired, hold the stream, create a new aligned snapshot and epoch, and report missing transitions separately. Keep historical certification on hold for the affected interval until every missing event is independently recovered and reconciled. New optional columns may remain unprojected under a compatible contract. Stop on key, precision or meaning changes until remapping, replay scope and downstream tests are approved.

## SQLite current-state example

Assume one source epoch, non-null tenant and key, monotonically increasing integer version per key, full images and a primary key on (tenant, id). Within a serialized transaction reject conflicting images at equal version against the ledger and within the batch. Collapse identical duplicates. Represent removal as deleted=1 and retain its version beyond the replay horizon. A key change retires the old identity and adds the new one together. A broker compaction tombstone alone needs connector interpretation.

```sql
INSERT INTO current_rows(tenant,id,version,amount,deleted)
VALUES (?,?,?,?,?)
ON CONFLICT(tenant,id) DO UPDATE SET
  version=excluded.version, amount=excluded.amount, deleted=excluded.deleted
WHERE excluded.version > current_rows.version;
```

Compare active rows and deletion markers against independent expectations. Commit output and progress together where possible. Otherwise durably stage before acknowledging capture and verify sink effects before advancing publication. Reject overlapping stale writers. Replaying twice must match an independent reconstruction, including deletes.

## Evidence and limits

Reviewed 2026-12-24. Verify deployed versions. [PostgreSQL logical decoding](https://www.postgresql.org/docs/current/logicaldecoding-explanation.html) covers exported snapshots and crash redelivery. [Debezium PostgreSQL](https://debezium.io/documentation/reference/stable/connectors/postgresql.html) describes incremental snapshot windows. [Airbyte deduplication](https://docs.airbyte.com/platform/using-airbyte/core-concepts/sync-modes/incremental-append-deduped) depends on source delete signals. Check [dlt cursor behavior](https://dlthub.com/docs/general-usage/incremental/cursor) before assuming lag preserves deduplication.
