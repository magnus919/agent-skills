# MQTT delivery on Mosquitto

| Mechanism | Operational consequence |
| --- | --- |
| Topic names and filters | Topics are case-sensitive UTF-8 strings. A publisher sends a concrete name. A subscription can match exactly, use `+` for one whole level, or end in `#` for zero or more levels. `sensors/#` includes `sensors` itself. A leading wildcard misses topics beginning with `$`. Subscribe explicitly to `'$SYS/#'` if authorized. |
| QoS 0 | No MQTT acknowledgement. Offline queuing is off by default. Treat gaps as possible under loss or disconnect. |
| QoS 1 | At-least-once across each MQTT leg. A PUBACK is from the broker or recipient of that leg. It does not prove subscriber receipt or a subscriber's business action. Deduplicate with an application event ID. |
| QoS 2 | Exactly-once protocol delivery on a QoS 2 link. More handshake state and latency. Subscriber delivery also depends on granted subscription QoS, intermediaries, and session lifetime. External side effects still need idempotency. |
| Retained PUBLISH | Broker keeps the most recent retained record for a topic and can replay it to new subscriptions. A retained zero-length PUBLISH deletes that record. Require explicit authorization for deletion. MQTT 5 Retain Handling, RAP, shared subscriptions, ACLs, and Message Expiry can change what is seen. |
| Last Will | The broker can publish when a client loses its connection without a normal DISCONNECT. MQTT 5 adds Will Delay and a DISCONNECT reason that requests publication. Session expiry can make the Will fire earlier than the delay. Test network failure, reconnect, and clean shutdown separately. |

## Recover offline delivery

For MQTT 3.1.1 use a stable unique client ID and Clean Session false.
For MQTT 5 use a nonzero Session Expiry Interval, then reconnect with the same
ID and Clean Start false to resume. Inspect CONNACK Session Present. A first
connection may create a fresh session with Clean Start true and nonzero expiry.
The subscriber must establish its subscription before going offline. QoS 1/2
traffic sent in that window is subject to the effective QoS, expiration, queue
limits, and available state. A stable ID shared by two live clients causes
session takeover and reconnect churn. Broker persistence is independently
required for session state to survive a broker restart.

In a disposable loopback lab, establish a durable MQTT 5 subscription and then
publish while offline. `-E` exits after subscription acknowledgement. Use a
fresh test client ID per experiment.

```sh
mosquitto_sub -h 127.0.0.1 -p 18883 -V mqttv5 -i lab-offline \
  -c -x 120 -q 1 -t 'lab/offline' -E
mosquitto_pub -h 127.0.0.1 -p 18883 -V mqttv5 -q 1 -t 'lab/offline' -m 'queued'
mosquitto_sub -h 127.0.0.1 -p 18883 -V mqttv5 -i lab-offline \
  -c -x 120 -q 1 -t 'lab/offline' -C 1 -W 5
```

A publish sent before the SUBACK is a different experiment. Treat MQTT 5
Message Expiry and Session Expiry as separate clocks. Message Expiry governs
message lifetime, including time in queues or retained storage. Session Expiry
governs subscriptions and outstanding state. Review long-lived legacy clients
for server-side `persistent_client_expiration` before accumulating unused state.

## MQTT 5 features to check close to the client

- `$share/group/filter` distributes work to one matching session per group.
  A parallel ordinary subscription can also receive a copy. Do not assume
  round-robin order or retained replay on joining a shared subscription.
- Receive Maximum limits simultaneous unacknowledged QoS 1/2 PUBLISH packets
  in the direction advertised by the peer. Maximum Packet Size covers the
  encoded packet. The same message may exceed an intermediary's limit.
- Topic aliases are per connection. Re-establish them after reconnect.
  Response Topic and Correlation Data are application-level request/reply
  metadata. They require ACL and expiry design. The broker does not execute
  the request. `mosquitto_rr` can exercise a cooperating MQTT 5 responder.
- Distinguish CONNACK, SUBACK, PUBACK/PUBREC, and DISCONNECT reason codes.
  Older MQTT versions provide less detailed negative feedback.

- [MQTT 5 standard](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)
- [MQTT 3.1.1 standard](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)
- [Mosquitto subscriber options](https://mosquitto.org/man/mosquitto_sub-1.html)
- [Mosquitto request/response utility](https://mosquitto.org/man/mosquitto_rr-1.html)
