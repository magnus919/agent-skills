# Stateful streaming and reader-visible recovery

Use this reference when continuous refinement depends on event-time joins or windows, a mutable change feed, or a stale consumer view despite healthy ingestion. Start from the [incremental loading and CDC](incremental-and-cdc.md) source contract and use [recovery](orchestration-and-recovery.md) and the [replay plan](../templates/replay-plan.md) for repairs. Route decisions about whether a workload warrants continuous serving to `data-architect`.

## Define time, order and changes

- Record business event time, source commit time and position, arrival time, publication version and reader visibility separately. Specify timezone, event identity, the ordering domain, and effective time versus when a correction became known. Compare positions only within their defined source ordering domain.
- Set the watermark strategy, idleness policy, allowable lateness and correction behavior. A watermark expresses progress under an input policy. It can stall behind a slow or idle dependency. An idle input may later resume with older events. Size state and dedupe retention for that policy and the recovery horizon. Define an explicit repair or late-event path for data arriving after state is evicted.
- Choose the temporal contract. An event-time as-of join uses the dimension version effective at the event. A current lookup answers with state available at lookup time. If a previously published as-of result should be corrected, verify that the installed join and sink can express the retraction or replacement. Otherwise perform the correction through a retained-input repair.
- Choose the output and reader contract together. Append events, latest-value updates, row-level before/after changes, and current snapshots support different consumers. Define the key, version fence, delete representation, and duplicate rules. When a delete retires an identity, retain its version fence or equivalent through allowed replay. Skipping overwrite or delete snapshots can leave the reader stale even when it is keeping up.

## Locate reader-visible failures

Start with one known source mutation or an authorized canary. Follow the same key, source position and source epoch through the path. Preserve progress and commit evidence before any reset.

| Observation | Evidence and response |
|---|---|
| Capture is fresh and a join emits late or stops | Inspect watermarks and per-input progress, including idleness and reactivation, event timestamp validity and state growth. Verify the late policy with a resumed input and a correction. |
| Consumer offsets and checkpoints advance while the actual reader is stale | Compare the last successful processor checkpoint with the corresponding sink commit and active table snapshot or generation. Then check reader poll, pinned snapshot, cache and permissions. Probe the actual endpoint through the normal read path and record the first visible correct result. |
| Current state is stale after a mutable write | Check the reader's version and whether it consumes append events, upserts, or a complete changelog. Probe update and deletion independently, including after a physical rewrite. |
| One dependency is behind | Expose per-input progress or a coherent cutoff and the contract's partial or stale result. Do not infer absence from incomplete input. Verify what clients see when the source resumes. |
| A checkpoint advances after an ambiguous write or only one sink commits | Reconcile each sink's visibility and durable receipt separately. Replay missing effects using stable operation identities. Hold dependent publication when an effect is unknown. |

For recovery, keep source position and target effect atomic where supported. When they are separate, use a durable staging, idempotency or transaction fence paired with an independent destination read. Confirm the actual guarantee for every external sink. Preserve delete fences and replay positions during maintenance. Keep replays isolated from production actions and check source and sink retention before repair.

## Worked correction

A card was active from effective time 0, and the payment at event time 2 was published as active. At observation 7 a restricted status effective at time 1 arrives. There is no intervening card version between effective times 1 and 2, so restricted applies to this payment. The consumer contract allows corrections, so publish a new version or retract and replace the historical enrichment. At observation 8 another update activates the card effective at time 4. The corrected as-of status for the payment is restricted and the latest card status is active. If the card feed is only known through observation 5, label the card fields provisional or unknown per policy and expose that frontier. A delayed, older payment version following a confirmed delete cannot restore the row.

Verify the initial result, late correction, independent latest view, deletion and stale replay with expected keyed rows at each cutoff. In a pinned local experiment with delta-rs 1.5.0, the row-level feed carried the update and delete, and compaction contributed no logical changes. An independent DuckDB 1.5.3 snapshot reader agreed on the final rows. A restarted ordered writer used a recorded application transaction version to avoid repeating an insert after commit but before the progress receipt. The experiment used local files and one writer. Before relying on a deployment, repeat the relevant checks with its exact source, connector, format, catalog, reader, maintenance and external effect boundary.

References for version-sensitive behavior. [Flink SQL joins](https://nightlies.apache.org/flink/flink-docs-stable/docs/sql/reference/queries/joins/), [Flink watermarks](https://nightlies.apache.org/flink/flink-docs-stable/docs/dev/datastream/event-time/generating_watermarks/), [Delta change data feed](https://docs.delta.io/delta-change-data-feed/), [Iceberg Spark streaming](https://iceberg.apache.org/docs/latest/spark-structured-streaming/), [delta-rs application transactions](https://delta-io.github.io/delta-rs/latest/usage/writing/idempotent-writes/), [Kafka delivery semantics](https://kafka.apache.org/design/).
