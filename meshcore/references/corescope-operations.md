# CoreScope troubleshooting, recovery and tuning

Use the [deployment reference](corescope-deployment.md) for first-time setup and the [monitoring reference](corescope-monitoring.md) for RF and dashboard interpretation. Start with read-only evidence. Confirm the target, scope, and rollback path before changes.

## Locate the failing boundary

| Symptom | Check first | Follow through |
|---|---|---|
| No packets on the local capture output | Existing capture logs, transport, radio firmware, region/preset, antenna and known traffic | Isolate BLE/serial/TCP using the capture runbook. Compare LoRa parameters with a known transmitter. |
| Capture sees traffic, broker subscriber sees none | Resolved broker, exact topic, ACLs, TLS/cert chain, client ID, capture-side upload filter | Connect from the actual service network, verify CONNECT and subscription/publish results, and compare the wire topic. With WebSockets check the listener path, including the publisher release's per-broker setting where supported. |
| Broker has packets, dashboard is empty | Ingestor log and effective configuration, MQTT receipt activity and writes | Check for `MQTT_BROKER` overriding JSON, case-sensitive per-source filters, global whitelist/blacklist, and whether the payload has usable `raw` hex. If receipt is fresh but writes stall, also check decode/filter drops, backfill/ingest buffer, writable path, free disk and SQLite writer contention. |
| Observers appear but there is no recent traffic | Is the listed observer backed by fresh packet traffic, or by retained status? | Confirm a fresh sample of `/packets`; status alone can create metadata. Compare packet reception time and region to the UI window, then inspect DB path agreement between services. |
| Node missing or route looks wrong | Packet view with cleared filters, observer coverage and raw path | Check ADVERT validity and geographic handling, `nodeBlacklist`, hidden name prefixes, short-prefix collisions and direct/TRACE semantics. Avoid drawing a unique path from an ambiguous hop. |
| HTTP available but queries incomplete | `/api/healthz`, `X-CoreScope-Load-Status`, rebuild/backfill logs, direct API access | A warming server may answer HTTP before the store is ready. Watch loaded counts and source freshness rather than restarting a progressing load. Readiness can precede completion of some backfills. |
| Packets advance on refresh but Live stalls | Browser Network panel for `/ws`, VCR mode and server/reverse proxy timestamps | Verify the proxy forwards upgrades, WebSocket origin is allowed, and idle timeouts allow the feed. A `403` can indicate origin policy. Compare direct origin with CDN and check `Age` and cache status on API responses. |
| Recent feed stops after a broker restart | Ingestor re-subscription/acknowledgment and stale source clocks | v3.19.0 retries a rejected re-subscription that previously could appear successful. Check the running version and confirm a fresh post-reconnect write. |
| Analytics show sparse points or changing counts | Chosen time window, filters, retention, store budget and counts of observations versus transmissions | Compare the same query/view through the deployed API and UI. Check for reporting changes between versions and do not infer an RF failure from a different sample. |

Read-only commands for the local example:

```sh
docker ps --filter name=corescope
docker logs --since 20m --tail 200 corescope
docker stats --no-stream corescope
curl -sS -i http://127.0.0.1:8080/api/healthz
curl -fsS http://127.0.0.1:8080/api/stats
curl -fsS http://127.0.0.1:8080/api/perf
curl -fsS http://127.0.0.1:8080/api/perf/io
curl -fsS http://127.0.0.1:8080/api/perf/sqlite
curl -fsS http://127.0.0.1:8080/api/perf/write-sources
```

`/api/healthz` can include per-source `ingest_liveness`. `lastReceiptUnix` tracks ingress, while `lastMessageUnix` tracks handled writes. Compare both over time to the expected traffic rate. A stale receipt clock points upstream or to idle RF traffic. Fresh receipts with stale writes narrow the search to filtering, decoding and the write path. Missing liveness can mean no readable stats file or no published counters. When separating the processes, give both the same private accessible `CORESCOPE_INGESTOR_STATS` path. Check the timestamp and deltas on the stats endpoints. An empty or stale stats sample can coexist with HTTP 200. [Health implementation](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/cmd/server/healthz.go) · [Ingestor stats](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/cmd/ingestor/README.md) · [API schemas](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/docs/api-spec.md)

## Optimize with a baseline

Capture input receptions per minute by source, DB/WAL size and growth, CPU/RSS, container restarts, HTTP ready time, store load completion, and latency for the specific read that users find slow. Include incident windows with high RF load or retention work. Apply one change at a time and repeat comparable observations. Keep the data and query windows users need and define a rollback threshold before adjusting them.

| Bottleneck | Start here | Verify the trade-off |
|---|---|---|
| Disk growth | Estimate data rate from SQLite observations and WAL, then set a positive `retention.packetDays` to bound retained telemetry. CoreScope omits age pruning for packets at 0/unset. Set retention independently on enabled client datasets. | The ingestor owns pruning. Confirm history obligations and take a backup before shrinking retention. Pruning frees pages for reuse before disk size falls. |
| Database file stays large after prune | Check WAL, reader behavior and SQLite auto-vacuum mode. Use gradual `db.incrementalVacuumPages` where supported. | Existing databases may need a one-time full `db.vacuumOnStartup` conversion. Allow about twice the database size in free space and a maintenance window. It runs before MQTT subscription, so account for possible missing data. Disable the one-time option after success. |
| Memory pressure or slow startup | Inspect tracked store memory versus process RSS and container limit. Set `packetStore.retentionHours` and `packetStore.maxMemoryMB` to the needed working set. A positive `packetStore.hotStartupHours` loads a recent slice first and fills the rest in the background. | The store budget covers its data and caches, while RSS includes more. Test old-window reads and distinguish HTTP bind, readiness and completed load. `db.load.chunkSize` trades earlier first response against additional SQL trips. |
| GC churn or OOM | Check whether `GOMEMLIMIT`, `runtime.maxMemoryMB` or the server's derived soft limit is taking effect. Leave headroom for Go, cgo SQLite and the other processes. | The Go limit is soft. Compare GC/CPU and packet throughput after changing it. Collect `/api/perf?mem=1` selectively because it walks the store. |
| Slow queries or proxy timeouts | Narrow time/region/observer filters, review `listLimits` and applicable `cacheTTL`, and compare direct-origin and CDN latency. | Bigger list limits increase work and response size. Keep the separate bulk health limit low unless measured demand warrants raising it. For slow node reach on a large DB, evaluate opt-in `retention.hopIndexDays` against added disk and write overhead. Return it to 0 and run the supporting ingestor before rolling back to a release without the setting. |
| Ingest queue or SQLite writer contention | Keep a single ingestor per telemetry DB. Match DB paths, inspect `/api/perf/write-sources`, and compare the receipt/write clocks during startup and retention operations. | `ingestBufferSize` bounds messages buffered during writer stalls. Raising it costs RAM and cannot fix sustained backpressure. Restrict noisy or unneeded broker sources at the subscription. Measure drops and recovery during known bursts before changing the limit. |

Avoid copying upstream benchmark numbers into capacity estimates. The maintainer's retention experiment isolates scheduling on a specific snapshot and load, and the general PERFORMANCE file is historical. [Database guide](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/docs/user-guide/database.md) · [Config options](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/config.example.json) · [Retention experiment](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/docs/performance/sqlite-retention-b5-2026-10-09.md)

## Back up, upgrade and restore

1. Record the previous image tag or digest, applied configuration, bind mounts and service ownership. Make an authenticated telemetry snapshot through `GET /api/backup` using an admin session or a configured strong API key. The handler uses SQLite `VACUUM INTO`. Check the nonempty result with `sqlite3 -readonly backup.db 'PRAGMA quick_check;'`. Account for server/proxy timeouts and temporary disk usage. If the HTTP snapshot cannot finish, schedule downtime and preserve the complete database file set after all DB processes stop. Verify a separate copy before relying on it.
2. Preserve configuration, themes and keys separately. For accounts, use the dedicated `users.db` snapshot and restore procedure, which covers deleted accounts and invalidating restored sessions. A telemetry snapshot alone cannot restore those settings. Store protected backups away from the host.
3. Review release notes before replacing the image while retaining its data mount. v3.19.0 rebuilds the telemetry `observers` table at ingestor startup and refuses unknown custom columns or null observer IDs. A content-hash backfill can request a server restart after changing stored rows. Enabled accounts upgrade `users.db` to schema v10, which v3.18.x refuses. Keep the pre-upgrade account snapshot for rollback.
4. Before replacing SQLite state, stop every process that uses that DB and preserve the current DB together with its WAL/SHM/journal sidecars. Restore the verified snapshot with the correct ownership in the now-clean target path, keeping old sidecars with the preserved original. Restart with the matching app/config versions and verify readiness, expected historical samples, fresh packet ingest and live updates. Keep the recovery set until the checks pass.

[Deployment backup and restore](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/docs/deployment.md#backup--restore) · [Account backup and restore](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/docs/user-guide/accounts.md#backups) · [v3.19.0 upgrade notes](https://github.com/Kpa-clawbot/CoreScope/blob/v3.19.0/docs/release-notes/v3.19.0.md)
