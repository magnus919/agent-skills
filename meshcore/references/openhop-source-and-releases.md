# openHop release, hardware and implementation evidence

Snapshot checked 2026-12-08. Before advising a live change, resolve the running software and hardware, then recheck the upstream release channel and asset list.

| Component | Published baseline | Evidence and what to record |
|---|---|---|
| Repeater host | [1.1.5](https://github.com/openhop-dev/openhop_repeater/releases/tag/1.1.5), 2026-12-06 | Tag resolves to `633bced4a9971b69a43ac5b9efe680b8426abf99`. Host release lists no separately uploaded binaries. Record installed commit or image digest and Core dependency. Dashboard localization and complete selected-window CRC history are among this release’s changes. |
| Core Python library | [v1.1.4](https://github.com/openhop-dev/openhop_core/releases/tag/v1.1.4), 2026-12-06 | Tag resolves to `7a38fb59ef4aea75b8d8532e21550a1e0ecb9a33`. The [Repeater packaging](https://github.com/openhop-dev/openhop_repeater/blob/1.1.5/pyproject.toml) pins 1.1.4. Includes CH341 IRQ handling, preamble-aware companion response timeouts, and TCP modem power reporting fixes. Development host builds may resolve Core from a moving branch. |
| Modem firmware | [v1.4.2](https://github.com/openhop-dev/openhop_modem/releases/tag/v1.4.2), 2026-11-16 | Tag resolves to `589f3f495709ba75839f7d13fef545a5b7948b2a`. Release lists 23 board ZIPs and a SHA-256 manifest. Record exact environment, asset hash, physical bootloader and transport. |
| Browser flasher | [Maintainer source snapshot](https://github.com/openhop-dev/openHop-Modem-Flasher/tree/be3e9a8b4e88a819cdaa8d78b023e26abe832c1e) | Flasher code and hosted deployment move independently. Its eligible stable-release catalogue and fallback tag can differ from the modem’s source tree. Verify the offered bundle, board and metadata before write. |
| Docs | [Pinned documentation source](https://github.com/openhop-dev/openhop_docs/tree/8eabda76c2b212f118bf2b1dc9b0bd201e7e119e) | Docs can track development. Compare each control to the installed source or readback. |

## Find the exact v1.4.2 target

The release packages are named `openhop-modem-<environment>-v1.4.2.zip`. This is the published asset inventory, grouped by supported packet transport using the [board guide](https://docs.openhop.dev/projects/openhop-modem/device-setup/).

| Packet transport | Published environments |
|---|---|
| Wi-Fi TCP and USB | `heltec_v3`, `heltec_v4`, `heltec_v42`, `heltec_v43`, `heltec_tracker_v2`, `ikoka_stick`, `xiao_wio_sx1262`, `photon_1w_xiao_esp32c6`, `lilygo_t3s3`, `lilygo_tbeam_s3_supreme`, `lilygo_tbeam_1w`, `rak3112_wismesh`, `station_g2`, `station_g3` |
| USB only | `heltec_t114`, `rak4631_usb`, `xiao_nrf52_wio`, `rak3401` |
| Ethernet TCP with USB fallback | `rak4631_wismesh_eth` |
| Ethernet or Wi-Fi TCP | `esp32_p4_nano`, `esp32_p4_nano_v3` |
| Ethernet TCP | `ethermesh_1w`, `ethermesh_1w_v3` |

Use physical board identity and the [tagged build environments](https://github.com/openhop-dev/openhop_modem/blob/v1.4.2/firmware/platformio.ini) for matching. The 1.0 series established the openHop rebrand and packaged factory images. The 1.1/1.2 series added USB RAK4631, RAK Ethernet and RAK3401 support over successive versions. 1.3 added Wi-Fi controls and expanded telemetry. 1.4.0 added Wi-Fi recovery and T-Beam 1W, and 1.4.2 added P4 profiles, RF controls, DHCP routes and nRF52 recovery changes. Use the individual [release notes](https://github.com/openhop-dev/openhop_modem/releases) to verify a specific fix and its board coverage.

## Trace a claim

| Claim or discrepancy | Source for the installed baseline |
|---|---|
| Defaults, per-radio overrides, backends and validation | [Configuration template](https://github.com/openhop-dev/openhop_repeater/blob/1.1.5/config.yaml.example) and [loader/factory](https://github.com/openhop-dev/openhop_repeater/blob/1.1.5/repeater/config.py) |
| Host installer versus packaged runtime | [Managed install/upgrade source](https://github.com/openhop-dev/openhop_repeater/blob/1.1.5/manage.sh) and release/deployment metadata |
| Policy precedence and runtime egress | [Policy engine](https://github.com/openhop-dev/openhop_repeater/blob/1.1.5/repeater/policy_engine.py), [forwarding engine](https://github.com/openhop-dev/openhop_repeater/blob/1.1.5/repeater/engine.py), [Core RF Fabric](https://github.com/openhop-dev/openhop_core/blob/v1.1.4/src/openhop_core/rf_fabric/fabric.py) |
| Host/modem protocol and reconnect | [Core USB driver](https://github.com/openhop-dev/openhop_core/blob/v1.1.4/src/openhop_core/hardware/usb_radio.py), [TCP driver](https://github.com/openhop-dev/openhop_core/blob/v1.1.4/src/openhop_core/hardware/tcp_radio.py), [modem setup](https://github.com/openhop-dev/openhop_modem/blob/v1.4.2/firmware/src/main.cpp) |
| Flasher support versus bootloader and update compatibility | [Modem install guide](https://github.com/openhop-dev/openhop_modem/blob/v1.4.2/INSTALL.md), [P4 layout admission](https://github.com/openhop-dev/openhop_modem/blob/v1.4.2/docs/p4-silicon.md), released checksums and deployed flasher catalogue |

The sampled Heltec V4, P4 Nano v3 and RAK4631 Ethernet v1.4.2 release ZIPs matched the release SHA-256 manifest. All 15 inner files listed in their checksum manifests matched. P4 metadata declared the 301–399 profile and a factory image at offset zero. The RAK package contained a nested Nordic DFU manifest, BIN and DAT.

Focused baseline logic tests passed locally against the pinned source using Python 3.14 on macOS (71 Core, 301 Repeater). They cover Core Fabric selection and TX context, LoRa airtime, Repeater policy and region wiring, per-radio egress and duty-cycle accounting, CAD logic, MQTT neighbour publication and modem HTTP sensor parsing. They exercise test doubles and software logic.

Check implementation, tag and published asset separately. Commits and archive layout are research evidence. A specific device still needs bench tests for flash, restore, power, RF range, throughput and update recovery.
