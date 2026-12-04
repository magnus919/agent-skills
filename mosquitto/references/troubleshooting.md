# Diagnose from listener to delivery

Record the time, versions, service identity, client ID, transport, and exact
stage of failure. Compare the client's network and hostname with the broker's
view. Treat MQTT debug logs as sensitive. Capture short windows and redact
secrets and application topics before sharing.

| First failing observation | Check next |
| --- | --- |
| No broker process or immediate exit | Inspect logs from first startup. Check effective config and include order, port already in use, removed directives, plugin path/ABI, key and auth-file permissions, and writable persistence paths. |
| Refused connection | Check proxy or host listener and bind address using `ss -ltnp` on Linux or `lsof -nP -iTCP -sTCP:LISTEN` on macOS. Verify container mapping, address family, and loopback-only default. |
| TCP timeout | Resolve the target from the actual client environment. Check firewall, security group, routing, proxy, or Service endpoints. Compare with an authorized check on the broker host. |
| TLS or WebSocket failure | Verify transport and port, certificate chain/SAN, clock, SNI, client cert, trust roots, and TLS libraries. For WSS verify HTTP upgrade, path, and subprotocol. |
| CONNECT rejected | Decode CONNACK. Check MQTT version, credentials, cert-to-user mapping, listener-specific policy, plugin state, and client ID requirements. |
| CONNECT succeeds, SUBACK rejects | Verify exact filter spelling and the appropriate subscribe permission. Compare different filters against static or Dynamic Security behavior. |
| SUBACK succeeds, message absent | Check publisher acknowledgement and subscriber receipt separately. Check topics, outbound read permission, publisher writes, expiry, retained options, session presence, queue drops, shared groups, and bridge mapping. |
| Disconnect or reconnect churn | Correlate both endpoints' errors. Check duplicate client IDs, keepalive/proxy idle timeout, packet limits, resource pressure, expiry, and jittered client reconnect. |

## Remote TLS and MQTT checks

From the affected client network, verify the certificate chain and DNS name
with OpenSSL. Use a bounded command timeout provided by the environment.

```sh
openssl s_client -connect broker.example.net:8883 \
  -servername broker.example.net -verify_hostname broker.example.net \
  -verify_return_error -CAfile trusted-ca.pem </dev/null
```

Use `-verify_ip` for an IP SAN. For mTLS, supply the approved client
certificate and private key locally. For WSS the TLS check must be followed
by a WebSocket-aware MQTT client.

For Mosquitto 2.1 client tools, prepare separate protected option files for
the subscriber and publisher, with one option per line. Example option keys
are `-h`, `-p`, `--cafile`, `-u` and `-P`. With 2.0, use the client's
default config mechanism, for example `mosquitto_sub` and `mosquitto_pub`
in a private `XDG_CONFIG_HOME` on Unix. Keep auth material out of command
arguments, chat, and shared logs. Pass exact fresh test topics from the
approved namespace. Start the subscriber, observe SUBACK in its debug
output, then publish from another terminal.

```sh
mosquitto_sub -o /private/observer.opts -V mqttv5 -d -q 1 \
  -t 'health/instance-a/run-123' -C 1 -W 15
mosquitto_pub -o /private/publisher.opts -V mqttv5 -d -q 1 \
  -t 'health/instance-a/run-123' -m 'nonce-123'
```

Compare expected and observed payload and record protocol outcomes without
copying credentials or full traces. Check forbidden actions with an authorized
test identity and a known-working independent observer. A lack of delivery
alone is ambiguous. For an ACL deny on older MQTT, look at broker logs and
recipient behavior because the publisher may see a normal acknowledgement.
Even with MQTT 5, inspect the PUBACK reason. The 2.0 publisher can log a
rejected PUBACK and still exit with status 0.

For the loopback lab use the bounded probe. To inspect metrics with a
dedicated monitoring account use an explicit `'$SYS/#'` filter with a
short processing timeout. A missing metric could mean publication is
disabled, its interval exceeds the sample duration, or the observer lacks
read permission. Escalate with the first failing layer and its evidence.

- [Broker and signal reference](https://mosquitto.org/man/mosquitto-8.html)
- [Subscriber man page](https://mosquitto.org/man/mosquitto_sub-1.html)
- [Publisher man page](https://mosquitto.org/man/mosquitto_pub-1.html)
