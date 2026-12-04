# Mosquitto — deploy and troubleshoot MQTT brokers

## Why Install This Skill

A healthy TCP port can hide a rejected client certificate, an ACL mismatch, or
a subscriber whose session already expired. Give your agent a practical way to
find which layer failed and show the evidence for the fix.

Use the skill to set up TLS and topic permissions, migrate between Mosquitto
releases, back up broker state, or diagnose a slow subscriber. It includes
working examples you can adapt and a local test that proves a message made it
through the broker.

## What You Get

| Contents | What you can use it for |
| --- | --- |
| [Operations guides](references/) | Deployments, security, MQTT delivery, recovery, performance, bridges, and troubleshooting |
| [Templates](assets/) | A loopback lab, TLS listener, topic ACL, Compose service, bridge, and change record |
| [Diagnostics](scripts/mqtt_probe.py) | A local MQTT round trip and a read-only broker version check |

## Quick Start

From the installed skill directory, start a disposable broker in one terminal.

```sh
mosquitto -c assets/loopback.conf
```

Run this in another terminal. The probe uses a unique topic on the loopback broker.

```sh
python3 scripts/mqtt_probe.py roundtrip --port 18883
```

Expect a JSON result with `"ok": true` and `"mode": "roundtrip"`. Stop the lab
with Ctrl-C in the broker terminal.

## Triggers

- “Set up a Mosquitto broker with TLS and per-device topic access.”
- “Why did my subscriber stop receiving messages after reconnecting?”
- “Can I upgrade this broker without losing sessions or retained state?”
- “Help me diagnose a bridge that reconnects whenever the WAN drops.”

## Requirements

The guides cover Eclipse Mosquitto 2.0 and 2.1 and MQTT 3.1.1 and 5. The local
lab needs the Mosquitto broker, matching `mosquitto_pub` and `mosquitto_sub`
utilities on PATH, and Python 3.9 or newer on Unix. TLS setup also needs certificates and
a TLS-enabled build. The container example requires Docker Compose.
