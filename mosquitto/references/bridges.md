# Bridge edge and upstream Mosquitto brokers

A bridge is a client connection for selective topic forwarding. It has local
and remote session behavior, credentials, QoS, and queue constraints. A bridge
does not replicate a broker's session database. A load balancer alone will
not let a durable client resume on another broker.

1. Draw a directional topic map, including reverse paths through other
   brokers. Prefer disjoint namespaces and one direction per topic. A
   bidirectional broad wildcard can replicate messages repeatedly in a cycle.
2. Give each bridge distinct local and remote IDs. On the upstream broker,
   authorize exactly the bridge's imported or exported topic sets and use
   TLS server validation. Use a dedicated password or mTLS identity.
   Store any `remote_password` in a protected, untracked config file.
3. Check the negotiated `bridge_protocol_version`, received retained
   semantics, and `cleansession`. A persistent remote session can leave old
   subscriptions behind after changing inbound rules. Plan an explicit
   migration with a new ID or an authorized cleanup after state review.
   Check `try_private` if the remote broker rejects the private Mosquitto
   bridge extension. When turning it off, reassess loop and retained handling.
4. Use bounded jittered reconnect (`restart_timeout` base and cap), then set
   queue and expiry expectations for extended WAN outages. For `lazy` start
   verify the queue threshold and idle timeout. Verify what a remote broker
   accepts if retained data or MQTT 5 properties cross it.
5. Prove connection and forwarding separately. Notification topics are
   optional and record bridge status, not message delivery. With notifications
   enabled, use the documented default or `notification_topic`, and check
   `notifications_local_only` and local/remote ACLs. A retained connected
   value may be stale, so correlate with current logs and an authorized nonce.
6. Rehearse an upstream outage. Verify reconnect, backlog drain, duplicate
   handling, no reverse forwarding, and expected retained behavior.

The `assets/bridge-out.conf` authenticates with a client
certificate and verifies the hub's server name with the configured CA.
Configure the hub to require and authorize that client identity. The rule
`topic # out 1 telemetry/ sites/edge-a/` matches local `telemetry/#`,
strips `telemetry/`, and prepends `sites/edge-a/` upstream.
`in` reverses the source side. For a second direction, use a separate rule
with its own prefix and check for cycles. For remote password auth instead
of mTLS, provision a dedicated identity and switch only the bridge client
authentication settings. Keep server certificate verification enabled.

- [Bridge directives and defaults](https://mosquitto.org/man/mosquitto-conf-5.html)
- [Upstream bridge behavior](https://mosquitto.org/man/mosquitto-8.html)
