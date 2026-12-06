# MeshCore firmware releases and compatibility

For Mike Carper's fork, see [KeyMind Cascade releases and source](cascade-source-and-releases.md).

Source cut 2026-12-04. The [release inventory](firmware-release-index.md) lists every stable published release found in the official GitHub repository, its date and tag commit. All three v1.19.0 firmware tags resolve to `a2921870ce519bc05db29e1a8aa6d717ba19624c`. Features can still be compiled per role, board and transport at a shared commit. Keep firmware role/tag separate from the client and SDK version, packet-capture publisher version and CoreScope version.

## Answer a version-sensitive question

1. Collect the actual firmware role and exact version/build, hardware revision, relevant peer or repeater versions, and app/SDK version. Prefer device readback over a remembered download name.
2. Find the role-specific release and asset. Check the earlier candidate tag, the first tag containing the relevant change, the build flags and the client minimum where applicable. Release notes establish what upstream announced. A tagged source or flashed build establishes whether the selected implementation includes it. For a patch, report the proven affected interval only. Leave the earliest affected version open if the evidence only proves a fixed release.
3. Report what the feature or fix changes in practice and whether it requires both endpoints or intervening repeaters. Keep beta, tag-only and unpublished features visible as such. A version number on a custom build can differ from its true source and enabled features.

## Feature-bearing releases by role

Numbers below are firmware versions. Companion, repeater and room entries summarize the announced release scope and selected fixes. Find the complete per-role changelog and board assets in the linked [inventory](firmware-release-index.md). The Sensor and KISS columns embedded in the notes refer to source targets and applicable published images where independently verified.

| Train | Companion | Repeater | Room Server |
|---|---|---|---|
| 1.19 | Custom BLE name and additional CLI controls, selected board expansions, Wi-Fi mDNS discovery for the indicated Heltec V4 build. | Repeater telemetry push, shared read-only credential, Scope 0 handling and supported radio/board changes. | Shared firmware/board changes include additional hardware work. Use room release assets and code for availability of each feature. |
| 1.18 | Companion text CLI and receive-side support for Sensor subscriptions, device discovery UI, expanded multi-interface builds. | Minimal loop detection becomes the default, hidden-node discovery change, command handling and radio fixes. | Shared radio, board and validation fixes. Verify the chosen role target for board-specific changes. |
| 1.17 | New display UI, MCU temperature telemetry, interface groundwork, ESP32 BLE reconnect fixes, JSON config. | Revised receive/IRQ handling, role/board commands and power changes, JSON config. Patch important for FEM settings and T096 transmit. | Originating posts with `room.post`, boosted receive gain, JSON config and radio updates. |
| 1.16 | Extended ACK groundwork, neighboring discovery improvements, larger host frame and Wi-Fi reconnect changes. | Unscoped and advert flood limits, region shorthand and fix for discovery using nondefault path width. | Shared RF, platform and hardware changes. Check the exact variant for role-independent power and radio behavior. |
| 1.15 | Default scope support, binary group data, hardware and receive-gain changes. | Default scope/group data support in release notes, hardware changes and airtime controls. | Shared scope/group data changes and new EVB Pro target. |
| 1.14 | Multibyte paths and auto-add hop preference. Patch 1.14.1 updates the airtime budget and TX queue behavior. | Multibyte paths, loop detection, advert path width and neighbor discovery commands. | Multibyte paths and AGC/power work. Patch 1.14.1 notes include room MCU temperature. |
| 1.13 | Client-repeat/off-grid mode and UI/power work. | Receive-error stats and device/power improvements. | Hardware, power and Grove sensor additions. |
| 1.12 | BLE rewrite, Wi-Fi serial fixes, contact overwrite support and nRF low-power work. | Region names/CLI updates, error counters and zero-hop-on-boot advert change. | Sensor and clock-related fixes, zero-hop-on-boot advert and additional config controls. |
| 1.11 | Extended TRACE, node stats and device changes. | Extended TRACE and remote-login response fix. | Extended TRACE and remote-login response fix. |
| 1.10 | Scoped group sends, local discovery and remote GPS management. | Region support, local discovery and longer-uptime fixes. | Guest permissions, clock wrap and radio parameter changes. |
| 1.9 | Visible BLE PIN for longer, nRF storage work and queue behavior. | ACL, neighbor requests, and selected bridge variants. | ACL controls and new boards. |
| 1.8 | UI/hibernate changes and larger ESP32 contact capacity. | Neighbor removal and additional sensor support. | Identity controls and additional sensor support. |
| 1.7 | Rescue CLI, identity handling and UI changes. Patch series includes board, preamble and RX behavior changes. | nRF storage/OTA, sensor and radio handling updates. | Post synchronization retry fix and radio changes. |
| 1.6 | Telemetry requests and new devices. | Telemetry and neighbor list support. | Telemetry and new devices. |
| 1.5 | First published release in this train is 1.5.1, including auto-add contact preference with compatible clients and UI changes. | 1.5.1 display and device updates. | 1.5.1 adds unsynced counters and targets. |
| 1.4 | TRACE, received SNR handling and advert correctness fix. | TRACE and advert correctness fix. | TRACE, advert correctness fix and stats. |
| 1.3 | Custom group channels with a compatible mobile app, noted as app 1.5.0 or later. | Flood hop CLI and hardware additions. | Flood hop CLI, radio gain and hardware additions. |
| 1.2 | Room post acknowledgement compatibility change paired with Room Server v1.2.0. | Hardware variants and early logging/CRC work in patch releases. | Matching room acknowledgement change. Release notes also name a matching T-Deck firmware for that path. |

[Official v1.16 announcement](https://blog.meshcore.io/2026/06/06/release-1-16-0) · [v1.17 announcement](https://blog.meshcore.io/2026/08/09/release-1-17-0) · [v1.18 announcement](https://blog.meshcore.io/2026/10/15/release-1-18-0) · [v1.19 announcement](https://blog.meshcore.io/2026/12/03/release-1-19-0)

## Selected compatibility decisions and first verified versions

| Question | Before/after and what to verify | Evidence |
|---|---|---|
| Can I send 2- or 3-byte path prefixes through this mesh? | v1.14.0 adds multibyte paths. v1.13 and older legacy firmware is a compatibility risk on the full relay chain. The path width of the current packet and the repeater's originated advert width are separate. | [v1.14 Repeater](https://github.com/meshcore-dev/MeshCore/releases/tag/repeater-v1.14.0) · [Earlier source](https://github.com/meshcore-dev/MeshCore/blob/companion-v1.13.0/src/Packet.h) · [v1.14 source](https://github.com/meshcore-dev/MeshCore/blob/companion-v1.14.0/src/Packet.h) |
| Does my Companion support the new text CLI? | v1.18.0 introduces it. Official app v1.50.0 exposes the cited settings workflow. Check remote CLI permission independently. v1.17 has other Companion protocol support and multi-interface groundwork. | [v1.18 announcement](https://blog.meshcore.io/2026/10/15/release-1-18-0) · [v1.18 tagged command handling](https://github.com/meshcore-dev/MeshCore/blob/companion-v1.18.0/examples/companion_radio/MyMesh.cpp) |
| What is the telemetry push floor? | Sensor implementation and Companion receive support appear at v1.18.0. The Repeater subscription path appears in v1.19.0. An older telemetry request/response capability does not establish subscription support. Check role, receiver client, scope and permissions. | [v1.18 Sensor](https://github.com/meshcore-dev/MeshCore/blob/companion-v1.18.0/examples/simple_sensor/SensorMesh.cpp) · [v1.18 Repeater implementation](https://github.com/meshcore-dev/MeshCore/blob/repeater-v1.18.0/examples/simple_repeater/MyMesh.cpp) · [v1.19 Repeater](https://github.com/meshcore-dev/MeshCore/blob/repeater-v1.19.0/examples/simple_repeater/MyMesh.cpp) |
| What fixed Heltec T096 transmit or FEM persistence after 1.17.0? | The v1.17.1 notes identify the T096 transmit fix and a FEM RX gain preference persistence fix. After updating, read back the relevant repeater gain settings and repeat the same RF test. The Companion has its own limitations for these controls in this train. | [Patch notes](https://blog.meshcore.io/2026/08/14/release-1-17-1) · [T096 change](https://github.com/meshcore-dev/MeshCore/pull/3188) · [FEM change](https://github.com/meshcore-dev/MeshCore/pull/3137) |
| Did 1.16 introduce universal extended-ACK behavior? | The firmware added an extended format and preparation for subsequent client behavior. Check mixed repeater paths and supported clients before diagnosing retry limits from the version alone. Host frame changes in this release also do not define message payload limits. | [v1.16 release notes](https://blog.meshcore.io/2026/06/06/release-1-16-0) |
| Can I roll back across v1.17? | Upstream describes migration from binary config to JSON while retaining the old config for a possible revert. Preserve an authorized backup before upgrading and verify that subsequently changed settings and any identity/storage behavior are recoverable. | [v1.17 config migration](https://blog.meshcore.io/2026/08/09/release-1-17-0#json-config) |

### Selected v1.19.0 fixes

- Diagnose retries and long-running observer stats with the v1.19 ACK flood-path retry correction and duplicate-counter saturation change in mind. Reproduce with a comparable traffic window and firmware mix. [Retry fix](https://github.com/meshcore-dev/MeshCore/pull/3903) · [Counter fix](https://github.com/meshcore-dev/MeshCore/pull/3688)
- Check the exact board/radio when troubleshooting a companion USB link or a radio change. The release includes a Xiao ESP32-S3 WIO serial correction and a hot frequency-change fix for LR2021. [USB fix](https://github.com/meshcore-dev/MeshCore/pull/3726) · [LR2021 fix](https://github.com/meshcore-dev/MeshCore/pull/3692)
- KISS builds have separate board-specific fixes. v1.19 corrects build issues on several ESP32-S3 environments and the M5Stack Unit C6L USB CDC flags. These fixes are build evidence. Verify the actual modem artifact and serial session before diagnosing its RF path. [ESP32-S3 build fixes](https://github.com/meshcore-dev/MeshCore/pull/3667) · [C6L build fix](https://github.com/meshcore-dev/MeshCore/pull/3099)

### Earlier patch fixes worth checking in mixed fleets

- **v1.2.2:** early CRC/radio and board work is noted for all roles. Repeater adds logging options. v1.2.1 fixes selected OLED and TX LED behavior. [Release index](firmware-release-index.md)
- **v1.4.1–1.4.3:** ESP infrastructure OTA/configuration, CAD fixes and role-specific changes to default SF, T1000-E or room sync. On upgrade, read back the actual deployed RF parameters. [Release index](firmware-release-index.md)
- **v1.6.1–1.6.2:** Companion BLE contact-sync fix and shared Dispatcher improvements in 1.6.1. The 1.6.2 Repeater notes identify a direct-forwarding fix and list new sensor support. [Repeater v1.6.2](https://github.com/meshcore-dev/MeshCore/releases/tag/repeater-v1.6.2) · [Companion v1.6.1](https://github.com/meshcore-dev/MeshCore/releases/tag/companion-v1.6.1)
- **v1.7.1–1.7.4:** check per-board preamble fixes, BLE/T1000-E changes and later RX handling fixes. Room sync and keepalive behavior changed in 1.7.1. [Release index](firmware-release-index.md)
- **v1.8.1 / Repeater v1.9.1:** check the Heltec V3 power fix in 1.8.1, then the separate Repeater 1.9.1 login fix when the symptom is failed management login. [Repeater v1.8.1](https://github.com/meshcore-dev/MeshCore/releases/tag/repeater-v1.8.1) · [Repeater v1.9.1](https://github.com/meshcore-dev/MeshCore/releases/tag/repeater-v1.9.1)
- **v1.14.1 / v1.17.1:** duty-cycle enforcement via a token bucket, additional gain controls and queue fixes in 1.14.1. For v1.17.1 refer to the FEM and T096 patch row above and the patch's LR2021 and device-specific notes. [Companion v1.14.1](https://github.com/meshcore-dev/MeshCore/releases/tag/companion-v1.14.1) · [v1.17.1](https://blog.meshcore.io/2026/08/14/release-1-17-1)

For a refresh, add new published role rows to the inventory, dereference exact commits, audit board assets and regressions, and update decision rows only where the attribution is supported. Keep a sourced exclusion for external vendor forks, untested custom builds, and historical tag-only entries.
