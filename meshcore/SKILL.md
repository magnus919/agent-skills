---
name: meshcore
description: >-
  Set up, operate, troubleshoot, and develop for MeshCore LoRa networks. Covers
  Companion, Repeater, Room Server and sensor firmware, on-air and host protocols,
  release compatibility, KeyMind Cascade repeater firmware and LoRa OTA,
  openHop Repeater host software and Modem firmware, meshcore-packet-capture,
  MQTT observers, and CoreScope.
  Do not use for Meshtastic, generic LoRa or electronics work, or unrelated MQTT administration.
license: MIT
compatibility: Documentation requires no runtime. Identifying and testing radio behavior requires the relevant MeshCore hardware and firmware. Capture, firmware builds, and monitoring need the tools specified in their references.
---

# MeshCore

Start with the task and identify the relevant firmware role, exact version/build, board revision, radio parameters, host transport and client version. For an existing installation, use inventory and readback before proposing changes. A current documentation example can describe firmware newer than the installed release.

**External state changes.** Confirm the target, scope, and rollback path before acting. Read-only discovery may proceed without confirmation. Apply the gate before flashing, erasing, transmitting, changing an RF preset or identity, modifying a mesh node, or restarting a service. Use authorized captures, redact credentials and private channel material, and verify location disclosure preferences.

## Choose the reference

| Task | Load |
|---|---|
| Select firmware and radio, flash or pair, test a first message | `references/getting-started.md` |
| Operate or troubleshoot companions, repeaters, rooms and mesh coverage | `references/network-operations.md` |
| Interpret packet bytes, path hashes, forwarding, scopes, or reception evidence | `references/packet-format-and-routing.md` |
| Develop a client, integrate a serial/BLE/Wi-Fi device, use KISS or parse stats | `references/companion-and-host-interfaces.md` |
| Build or extend a telemetry/alarm node | `references/sensor-node-development.md` |
| Find which firmware version added a feature, fixed a bug, or changed defaults | `references/release-history.md` |
| Choose an openHop host/radio, install, migrate identity, or recover persistent state | `references/openhop-installation.md` |
| Flash, provision, or recover openHop Modem firmware | `references/openhop-modem-firmware.md` |
| Configure openHop policies, regions, RF Fabric, airtime or CAD | `references/openhop-operations.md` |
| Diagnose openHop startup, missed relays, modem transport, telemetry or observer publication | `references/openhop-troubleshooting.md` |
| Match an openHop board asset, host release, or Core dependency | `references/openhop-source-and-releases.md` |
| Install, migrate, or recover a KeyMind Cascade repeater | `references/cascade-installation.md` |
| Configure or tune Cascade retry, filtering, Radio2, power or observer behavior | `references/cascade-operations.md` |
| Restrict a Cascade channel to particular incoming scopes or diagnose rule precedence | `references/cascade-incoming-scope-policy.md` |
| Stage or recover a Cascade LoRa OTA update | `references/cascade-updates.md` |
| Trace a Cascade release, asset tag or repeater code path | `references/cascade-source-and-releases.md`, with `references/cascade-release-inventory.md` for tag lookup |
| Use the `meshcore-packet-capture` CLI, BLE/serial/TCP, MQTT, LetsMesh, or service installs | `references/capture-workflow.md`, then `references/configuration.md` or `references/deployment-and-troubleshooting.md` |
| Install CoreScope and connect a broker | `references/corescope-deployment.md` |
| Interpret CoreScope views, node and observer health, routes, signal and channels | `references/corescope-monitoring.md` |
| Diagnose ingest and Live feed, tune memory/SQLite, back up or upgrade CoreScope | `references/corescope-operations.md` |
| Verify source evidence, resolve a disagreement or refresh this skill | `references/source-index.md` and `references/firmware-source-audit.md` |

To migrate an existing installation of the former catalog entry, use `references/skill-migration.md`.

## Apply the right boundary

- A **Companion** is the radio endpoint for a client. Identify whether the selected build offers BLE, USB, TCP over Wi-Fi or Ethernet, or multiple interfaces. A **Repeater** forwards traffic according to its firmware and policy. A **Room Server** hosts its own room and access controls. A **Sensor** serves the telemetry supported by its board, firmware and receiver. Treat hardware and roles as separate attributes.
- Identify the protocol surface before decoding. On-air MeshCore bytes, Companion protocol messages, KISS modem records and MQTT observations have different envelopes and semantics.
- Preserve version boundaries. For a feature or fix, report the first verified published role tag, hardware/build or client constraints and the evidence. When a feature needs both endpoints or a repeater path, check the full chain.
- For openHop, identify the Repeater host, Core dependency, modem build, and transport separately. Confirm a modem handshake and known RF exchange before calling installation successful. Use `assets/openhop-repeater-change-record.md` for commissioning and rollback.
- For Cascade, verify the artifact's source and capabilities against the running hardware, role, flash layout and bootloader. Read back live RF and settings before tuning. Use `assets/cascade-repeater-change-record.md` for commissioning, rollout and rollback evidence.
- Before calling a Cascade behavior unsupported or recommending an upstream issue, check the installed revision and compiled controls, then trace how existing rules and settings compose. Separate a missing convenience command from an outcome the firmware cannot express.
- The Python capture publisher connects to **Companion** firmware. Route repeater or Room Server RF logging through a compatible observer gateway such as `meshcoretomqtt` and the exact build's logging support. CoreScope consumes compatible MQTT and does not depend on one specific upstream gateway.

## Done when

- For setup, identify the running role/version and prove the intended exchange between known endpoints. For diagnosis, state the first failing boundary and the evidence. Separate end-to-end success from a single observed packet.
- For firmware development, name the exact build target and source revision, verify the output artifact, and report host, bench and on-air results separately.
- For capture, verify a local observation and, when relevant, its expected MQTT publish. For CoreScope, correlate one fresh broker observation with the dashboard and advancing Live feed.
- For release questions, state the affected role and build, evidence and remaining uncertainty. Preserve the distinction between a tag, a released asset, and a feature exercised locally.

## When not to use

Use `electronics` or `esp32-development` for generic circuit, board bring-up and ESP32 work. Use the relevant deployment or broker specialist for general host and MQTT administration. This skill covers MeshCore-specific setup, interfaces and operational behavior. Meshtastic uses its own firmware and protocol.
