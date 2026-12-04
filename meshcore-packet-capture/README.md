# MeshCore Packet Capture and CoreScope Monitoring

Operate MeshCore Companion radio packet capture without reconstructing the upstream repository each time. The skill covers BLE, serial, and TCP connections, MQTT output, authentication, Docker, system services, NixOS, and evidence-first troubleshooting.

## Why Install This Skill

After installing it, your agent can configure and run the right transport, distinguish Companion radios from repeaters and RoomServers, publish packets to one or more MQTT brokers, and troubleshoot failures at the radio, broker, container, and service layers.

Your agent can also install and configure CoreScope, connect it to an MQTT feed, interpret packet paths and observer health, recover from ingestion stalls, and tune storage and memory based on measured workload.

## What You Get

| Path | Purpose |
|---|---|
| `SKILL.md` | Operational workflow, safety boundaries, routing, and completion checks |
| `references/configuration.md` | TOML/env schema, broker auth, topic templates, and packet filters |
| `references/deployment-and-troubleshooting.md` | Manual, managed, Docker, NixOS, and diagnostic procedures |
| [CoreScope deployment](references/corescope-deployment.md) | Install modes, MQTT configuration, and first-packet verification |
| [CoreScope monitoring](references/corescope-monitoring.md) | Packet, path, signal, observer, and channel workflows |
| [CoreScope operations](references/corescope-operations.md) | Troubleshooting, SQLite and memory tuning, backup, and upgrades |
| [Source indexes](references/source-index.md) | Upstream versions, evidence, and refresh notes |

## Quick Start

```bash
git clone --branch v2.2.1 https://github.com/agessaman/meshcore-packet-capture.git
cd meshcore-packet-capture
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -e .
meshcore-packet-capture --debug --no-mqtt
# Configure IATA + MQTT, then run:
meshcore-packet-capture --debug
```

For CoreScope, start with the loopback Docker example and MQTT setup in the [deployment guide](references/corescope-deployment.md).

## Triggers

Use this skill for `meshcore-packet-capture`, MeshCore Companion radios, BLE/serial/TCP packet capture, MQTT packet publishing, LetsMesh, `PACKETCAPTURE_*`, `config.toml`, Docker Compose deployment, systemd, launchd, NixOS, connection troubleshooting, or CoreScope installation, monitoring, and operations.

## Requirements

Python 3.11+, the upstream runtime dependencies, a MeshCore Companion radio, and access to the selected transport. MQTT publishing additionally requires a reachable broker and either password or token authentication. Docker hardware access is most reliable on Linux.

CoreScope self-hosting uses Docker or the native CoreScope services and needs a compatible MQTT feed for live monitoring.
