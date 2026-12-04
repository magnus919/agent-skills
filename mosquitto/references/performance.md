# Tune Mosquitto from measured workload

Start with active and total sessions, connection churn, message rate,
packet and payload percentiles, QoS mix, fanout, retained population,
offline duration, and target delivery latency. Sample host RSS, CPU,
file descriptors, disk latency, TCP retransmissions, container limits,
and broker logs. Capture the version, configuration, client workload, and
time window with every comparison.

Collect `$SYS/#` through a dedicated read-only observer. Check
`sys_interval` and metric presence for the running version. Separate gauges
such as connected clients and stored-message bytes from cumulative counters
such as dropped or sent PUBLISH counts. Derive rates from counter deltas,
handle restarts, and watch collection freshness. Broker unit/process metrics
and an end-to-end client measurement answer different questions.

## Knobs by symptom

| Observation | Measure and adjust |
| --- | --- |
| Offline clients or slow acknowledgements accumulate messages | `max_queued_messages` and `max_queued_bytes` bound the per-client outgoing queue above the in-flight window. The first configured cap wins. Budget for drops when limits are exceeded. Neither cap is a process-wide memory budget. Keep QoS 0 offline queuing off unless required. Expire stale sessions or messages deliberately. |
| High latency at high RTT | Compare `max_inflight_messages` and `max_inflight_bytes` with advertised MQTT 5 Receive Maximum and actual ACK timing. A bigger window may help throughput at the cost of more memory and replay. A window of one can serialize that send path at a throughput cost. Measure ordering and duplicates at the application boundary. |
| Disconnects on big publishes | Compare full encoded packet size with `max_packet_size`, and payload size with `message_size_limit`. Check both peers and bridges. Since 2.1 the broker's default packet cap is 2,000,000 bytes. MQTT 5 can advertise the packet cap and report some PUBLISH rejection reasons. |
| RSS or OOM kill | Measure worst-case fanout and offline storage. Use queue caps and expiry first. Where compiled with memory tracking, `memory_limit` caps tracked heap, with drop/disconnect behavior on allocation denial. Set OS/container limits with headroom for untracked allocations and socket buffers. |
| Reconnect storm | Check DNS, packet loss, cert expiry, proxy idle timeout, duplicate client IDs, TLS handshakes, reconnect backoff and jitter, listener limits, and open-file limits. Tune the responsible constraint and test a mass reconnect separately. |
| Periodic latency around persistence writes | Correlate timestamps with saves, DB size, and storage metrics. Adjust storage or autosave policy only with an explicit recovery-point budget. |

A starting queue budget per slow durable client is peak incoming matched
messages/s × tolerated backlog seconds, bounded independently by payload
bytes and message count. Estimate the broker-wide memory envelope using
concurrent slow clients, retained and in-flight state, connection buffers,
and implementation overhead. Mosquitto can share message storage between
recipients, so size this against observed RSS under representative fanout.

In an isolated benchmark, run warmup and steady state at a measured load,
then apply slow ACKs, offline sessions, and reconnect bursts separately.
Run one configuration change per comparison. Record publish and measured
receive rates, p50/p95/p99 latency, drop delta, queue growth and drain time,
CPU/RSS, and recovery. Repeat at the same workload and revert if delivery
or resource thresholds are exceeded. Avoid unrestricted load on a live broker.

- [Resource and queue configuration](https://mosquitto.org/man/mosquitto-conf-5.html)
- [Broker statistics topics](https://mosquitto.org/man/mosquitto-8.html)
