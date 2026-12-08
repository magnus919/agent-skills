# MeshCore — operate LoRa meshes and build connected devices

## Why Install This Skill

Choose firmware for a Companion, Repeater, Room Server, or Sensor. Your agent can guide first setup, troubleshoot with RF and observer evidence, and check which version introduced a feature or fixed a bug.

For integrations, use the on-air and host protocol references to choose the right interface and interpret captures. For development, start with a pinned Heltec V3 Sensor build and an offline telemetry example. The skill also covers the standalone `meshcore-packet-capture` publisher and CoreScope installation, monitoring, and operations.

## What You Get

| Reference | What it helps with |
|---|---|
| [First setup](references/getting-started.md) and [network operations](references/network-operations.md) | Hardware and role selection, pairing, first exchange, repeater and room setup, and troubleshooting |
| [On-air protocol](references/packet-format-and-routing.md) and [host interfaces](references/companion-and-host-interfaces.md) | Packet path interpretation, Companion transport framing, SDKs, and KISS |
| [Sensor-node development](references/sensor-node-development.md) | A build-qualified Sensor target, extension points, and what to verify at the receiver |
| [KeyMind Cascade setup](references/cascade-installation.md), [tuning](references/cascade-operations.md), [updates](references/cascade-updates.md), and [source and releases](references/cascade-source-and-releases.md) | Choose an exact Repeater image, tune forwarding and power, plan LoRa OTA, and trace firmware behavior back to the published build |
| [openHop host setup](references/openhop-installation.md), [modem firmware](references/openhop-modem-firmware.md), [releases](references/openhop-source-and-releases.md), and [commissioning record](assets/openhop-repeater-change-record.md) | Install on Linux or a managed host, match the modem image to the hardware, and recover the host and radio independently |
| [openHop operations](references/openhop-operations.md) and [troubleshooting](references/openhop-troubleshooting.md) | Tune RF and forwarding, configure sectors and backhaul, and trace faults through the host, modem, radio and observer |
| [Cascade repeater change record](assets/cascade-repeater-change-record.md) | Record firmware, RF tests, identity, configuration and rollback before deploying to a remote site |
| [Release history](references/release-history.md) and [release inventory](references/firmware-release-index.md) | Role-specific features, patch fixes, and tagged evidence |
| [Packet capture](references/capture-workflow.md) and [CoreScope](references/corescope-deployment.md) | Companion capture, observation publishing, broker setup, dashboard analysis, and tuning |
| [Firmware source audit](references/firmware-source-audit.md) and [source index](references/source-index.md) | Pinned sources, verification details, and separately versioned tooling |

## Quick Start

Install the catalog skill as `meshcore`. Give your agent the radio model, firmware role/version, app or transport, and intended task. Start with the [setup guide](references/getting-started.md) for a new node or [release history](references/release-history.md) for a mixed fleet. For an installed capture publisher, try `meshcore-packet-capture --debug --no-mqtt` on the selected Companion to verify local reception before configuring its MQTT outputs.

Already installed the former catalog entry? See [migration steps](references/skill-migration.md).

## Triggers

Use this skill for MeshCore firmware and protocol questions, LoRa setup for a MeshCore network, KeyMind Cascade repeaters and mOTA, openHop Repeater hosts and modem firmware, sensor telemetry development, release compatibility, `meshcore-packet-capture`, MeshCore MQTT observers, or CoreScope.

## Requirements

The documentation has no runtime dependencies. Radio workflows need matching hardware and a suitable client. The sensor example uses PlatformIO and the specified board target. The Python capture publisher and CoreScope have their own runtime and installation requirements in the linked references.
