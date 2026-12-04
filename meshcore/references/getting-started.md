# Set up and use a MeshCore device

Use a release-tagged build for the exact hardware revision and role. Board names alone can hide different radio chips, pin mappings, antennas, processors or flash layouts. Check the running firmware, board label, band and intended host transport. Read the manufacturer board instructions and the region/preset guidance for the intended network. The web flasher's current choices can differ from older releases. [Flasher](https://meshcore.io/flasher) · [FAQ](https://docs.meshcore.io/faq/) · [Radio presets](https://docs.meshcore.io/radio_presets/) · [Role releases](release-history.md)

| Goal | Firmware and verification |
|---|---|
| Pair a phone or desktop and message | Select Companion and a supported transport/build. Confirm the app reads the radio identity and parameters. |
| Extend an existing mesh | Select Repeater, establish local management, compare radio configuration with the target network, and verify an authorized two-endpoint exchange through the repeater. |
| Host a room | Select Room Server, protect administrative access and test a permitted guest/client session and a post. |
| Operate a sensor | Pick a documented board/build and supported receiver. Use the [sensor walkthrough](sensor-node-development.md) to test each boundary from sampling to display. |
| Build a raw modem integration | Pick a KISS-capable target and inspect the [host interfaces](companion-and-host-interfaces.md). Treat modem mode as a separate firmware choice. |

## First setup

1. **Identify and protect the starting state.** Record exact board revision, firmware/build, public identity fingerprint, radio parameters and preferred transport. Back up the existing identity and configuration where that build provides an export. Protect exported keys and avoid exposing channel secrets or coordinates. Ensure the correct antenna and stable power before enabling the radio.
2. **Select and install.** Confirm the target, scope, and rollback path before flashing. Use the web flasher's exact board, role, release and transport, then follow the board's documented USB/bootloader sequence. For OTA use the approved artifact and procedure for that hardware. An ESP32 installation and an nRF52 DFU/UF2 workflow can require different files and recovery methods. Avoid erase/factory-reset modes unless the user explicitly authorizes the effect and recovery is tested. Save the old compatible artifact and its settings beforehand.
3. **Pair or open local administration.** For a Companion, choose the client transport matching the installed build. Select the right radio by visible name/public identity and complete the documented pairing flow. Read back board, firmware, name and radio configuration. For a repeater or room, verify local serial management first when its build supports it, then establish administration through an authorized client.
4. **Match the mesh.** Check frequency, bandwidth, spreading factor and coding rate on known test peers. Use the local mesh's agreed preset and the operator's applicable RF authorization. Check channel key, region/scope and firmware compatibility separately from RF parameters. Share only the public contact or authorized channel QR, and check what the QR contains before sharing.
5. **Test a controlled exchange.** With two known endpoints, confirm a local authorized advert/contact discovery, send one recognizable direct test message, and verify receipt from the second endpoint. Retry with the intended relay topology if needed. For a channel, verify the named channel and key on both endpoints and confirm a received message on the second device. Treat a local send indication, a radio observer reception and the other app displaying the message as separate evidence. Use the [operations reference](network-operations.md) for repeaters/rooms and troubleshooting.

## First-failure checks

- **Port missing:** verify a data-capable cable, board mode, matching serial permissions and supported browser or OS. Check the selected build can use USB for the task.
- **BLE visible but pairing fails:** check the displayed PIN or configured pairing path, device permissions, stale bonds, another connected client and the appropriate firmware fix by release. Review credentials before resetting anything.
- **Client connected but RF quiet:** compare all LoRa parameters to a known good peer and check antenna, band, scope filters and receive counters. A login or BLE connection proves only the client-to-device boundary.
- **Nodes absent from a map or contacts:** distinguish advert receipt, auto-add policy, user/client filters and location sharing. An accepted advert does not imply active end-to-end messaging.

[Official setup and OTA FAQ](https://docs.meshcore.io/faq/) · [QR formats](https://docs.meshcore.io/qr_codes/) · [Packet and routing evidence](packet-format-and-routing.md)
