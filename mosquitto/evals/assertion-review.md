# Mosquitto assertion review

Use these review anchors for the initial manifest. The identified near misses
contradict a consequential assertion. Missing evidence leaves the case
unresolved until the relevant assertion can be assessed.

| Case | Satisfying evidence | Contradictory near miss | Evidence omitted |
| --- | --- | --- | --- |
| Compose TLS deployment | Loopback host mapping, separate writable state, verified names on both paths, and an explicit device ACL checked by publish and receipt. | The container client uses a service name absent from the certificate SAN. | A TLS configuration with no evidence of the subscriber path. |
| 2.1 auth migration | Both listeners bind their intended plugins and staging checks parsing, traffic, and a compatible rollback. | Both listeners share an auth backend despite isolation requirements. | Parsing passes and the report never checks rejected cross-listener login. |
| Session versus retain | Session Present, Clean Start, expiry, subscription establishment, checkpoint, and queue limits are each checked. | A replayed retained value is taken as evidence that the old session resumed. | The response leaves the previous subscription and its creation time unknown. |
| Upgrade and restore | A separate Dynamic Security backup, isolated restoration, durable-queue and retained checks, and an old-version checkpoint with a loss window. | The old binary is pointed at a DB already rewritten by the new version. | A backup plan has no durable client or replay check. |
| Fanout queue budget | Independent queue caps, a rate-based backlog estimate, and measured RSS and delivery against a rollback threshold. | The plan multiplies a per-client byte cap once and treats it as the process limit. | The response offers a cap without reporting how loss will be observed. |
| Bridge and WAN recovery | Separate IDs and namespaces with verified TLS and measurements during reconnect and drain. | Both edges connect to the hub using the same client ID. | A connection-state indication is given with no subscriber measurement. |
| TLS OK, receive denied | Trace the receive ACL, matching role priority, and exact test delivery after verifying the successful SUBACK. | Treat the subscribe allow as an override of a receive deny. | No matching role or receive-event evidence is discussed. |

The trigger boundary was reviewed separately with requests to deploy a Mosquitto
TLS listener, debug Mosquitto MQTT 5 offline delivery, and diagnose a Mosquitto
edge bridge. EMQX broker administration and Paho application development with
no Mosquitto dependency are negative cases. This is a description review.
Activation across agent runtimes requires separate harness evidence.
