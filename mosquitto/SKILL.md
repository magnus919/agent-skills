---
name: mosquitto
description: >-
  Operate Eclipse Mosquitto MQTT brokers. Use for installation, mosquitto.conf,
  MQTT 3.1.1 or 5 delivery, TLS and WebSocket listeners, password files and ACLs,
  Dynamic Security, bridges, persistence, backups, upgrades, performance tuning,
  and broker or client troubleshooting with mosquitto_pub and mosquitto_sub.
  Do not use for operating other brokers, generic IoT application architecture,
  or client SDK implementation without a Mosquitto behavior to investigate.
license: MIT
---

# Eclipse Mosquitto

Use the installed broker version and build as the configuration contract. Online
man pages can describe a newer branch than the package on the host. Ask for the
broker's startup banner or check `mosquitto -h`, the package or image digest, the
launch command, the effective configuration and include directory, and the
service UID. Check client tool versions separately.

## Workflow

1. **Identify the path.** Record broker and client endpoints, MQTT version, TLS
   termination, client identity, relevant topic or filter, and whether this
   involves a retained message, offline session, bridge, or live subscription.
   Gather the first failing event with its timestamp and broker/client logs.
   Redact secrets, payloads, TLS private keys, and identifying topic names.
2. **Choose the reference by decision or symptom.** Resolve release-specific
   syntax against the shipped manual, package, or corresponding source tag.
   Check release and distribution advisories before recommending a version pin.
3. **Confirm the target, scope, and rollback path before acting. Read-only
   discovery may proceed without confirmation.** This skill can modify broker
   state through deploys, restarts, credential changes, or MQTT publishes.
   Establish whether a controlled publish is authorized and reserve an isolated
   test namespace. Clearing retained state, dropping sessions, and replacing a
   persistence database require an explicit directive.
4. **Stage and verify.** Validate the candidate in the same version, packaging,
   and service identity. For production use, prove the listener and TLS identity,
   the intended authentication and authorization, and end-to-end delivery.
   For an outage, walk from process and network through TLS, CONNECT, SUBACK,
   PUBLISH acknowledgement, and subscriber receipt. Change one layer at a time.
5. **Close with evidence.** Record the tested version, active configuration,
   assumptions, the decisive observations and rollback trigger. Complete when
   the requested artifact passes its applicable checks or the reported symptom
   is resolved and verified at the affected endpoint. After three diagnostic
   passes without new evidence, give the observed results and the missing test
   or access required to continue.

## Load on demand

| Request or symptom | Open |
| --- | --- |
| Install, container networking, service paths, listeners, preflight, or migration | [Deployment](references/deployment.md) |
| TLS, mTLS, passwords, ACLs, Dynamic Security, proxies, rotation, or patching | [Security](references/security.md) |
| QoS, retained state, Last Will, sessions, wildcards, or MQTT 5 properties | [MQTT delivery](references/delivery.md) |
| Backup, restore, restart, upgrade rollback, persistence or file ownership | [Lifecycle](references/lifecycle.md) |
| Drops, memory pressure, reconnects, high latency, or load testing | [Performance](references/performance.md) |
| Edge forwarding, remapping, reconnects, or bridge failure | [Bridges](references/bridges.md) |
| Broker down, connection refused, TLS error, or connected without delivery | [Troubleshooting](references/troubleshooting.md) |

## Templates and diagnostics

- [Loopback lab](assets/loopback.conf) binds only IPv4 loopback with no persistence.
  Run from the skill root with `mosquitto -c assets/loopback.conf`.
- [TLS listener](assets/tls-password.conf), [topic ACL](assets/topic.acl), and
  [Compose service](assets/compose.yaml) provide a starting configuration.
  Provision credentials and storage as described in Deployment and Security.
- [Outbound TLS bridge](assets/bridge-out.conf) demonstrates one directional
  prefix mapping. Adapt the identity and prefixes using the Bridges reference.
- [Change record](assets/change-record.md) captures evidence, rollback triggers,
  and restore verification for a real broker change.
- Run `python3 scripts/mqtt_probe.py --help` for bounded loopback-only diagnostics.
  `roundtrip` publishes a non-retained QoS 1 nonce to a unique test topic.
  `version` subscribes only to the broker version metric, without publishing.
  Use the remote diagnostics in Troubleshooting for TLS and production paths.

## When not to use

For orchestration across many services, use the catalog's `docker-compose` or
`kubernetes` skill for the deployment layer. For SLO design across systems use
`site-reliability-engineering`. Use the relevant SDK or broker documentation
for client implementation or a different broker's configuration.
