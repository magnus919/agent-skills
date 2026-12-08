# Flash, provision and recover openHop Modem firmware

Before a write, confirm the physical board and revision, power, antenna, bootloader, intended host transport, published environment and recovery access. Identify whether you want a standalone Repeater or a modem for a separate host. Obtain the prior image and record current settings before making a role or layout change. Use the [release inventory](openhop-source-and-releases.md) to qualify the exact target.

## Choose the package and boot path

| Hardware | First install or recovery | Routine update |
|---|---|---|
| ESP32 with a supported release bundle | Use the exact board’s full/factory flash plan via the [openHop flasher](https://flasher.openhop.dev/) or pinned install guide. The factory image targets address zero and can overwrite NVS. | Select the matching app image for the installed bootloader and partition layout. In the browser, explicitly clear **Erase Device** for a firmware-only update. Where supported, use authenticated HTTP application upload or ArduinoOTA. |
| ESP32-P4 Nano or EtherMesh-1W | Select the physical board and let the flasher detect silicon. Use the matching full bundle with `firmware.json`. The P4 layout differs from ordinary ESP32. | App-only requires matching board/silicon metadata and validated installed bootloader and partition hashes. Stop on a rejection. Plan a deliberate full install with backup and physical access if appropriate. |
| nRF52 | Use the board’s supported DFU bootloader. Select the newly enumerated bootloader port. UF2 requires a compatible mountable bootloader volume. | Use the **inner** board-specific `firmware.zip` for serial/compatible BLE DFU. The outer GitHub ZIP distributes multiple artifacts. |
| RAK4631 WisMesh Ethernet Gateway | Select the Ethernet-specific `rak4631_wismesh_eth` build. Keep USB serial DFU available. | The web UI’s **Enter Bluetooth DFU** disconnects Ethernet and enters the bootloader. Use a compatible BLE DFU app with the inner DFU ZIP and verify runtime afterward. The bundled `firmware.ota` is groundwork. This build does not accept an Ethernet firmware upload. |

For P4, upstream’s SDK revision bands are 1–199 for the unqualified environment and 301–399 for `_v3`. Literal v3.0 and v2.x are outside these profiles. Use the native USB-Serial-JTAG connector on the Nano and the USB-UART bridge on EtherMesh. A flash or debug connector alone does not imply USB modem transport. For Station G3, power the motherboard through its documented supply even when the MCU daughterboard is plugged into USB. Follow the exact board’s download-button sequence. For T-Beam 1W, use the exact variant and documented supply. Do not substitute T-Beam-S3 Supreme binaries.

Use Chrome or Edge desktop and a data cable, close other serial holders, and verify the board choice and selected port before **Flash**. On nRF52, use the supported **Enter DFU mode** action or quick double-tap RESET if supported. Reopen the newly enumerated port. A transfer completion is evidence of a write. Separately verify boot, sustained power, transport handshake, RX and approved TX. For manual builds or recovery, follow the tagged upstream instructions for the PlatformIO environment, flash tool, offsets and bootloader. Verify SHA-256 for the extracted artifacts where published. A checksum provides integrity against the published digest.

## Bring the modem online

- **USB:** select a stable tty, verify device enumeration and service-user permissions, and arrange exclusive access. Close the browser flasher and serial console before starting the packet transport. USB CDC and USB-UART can show up with different device names. A debug console at 115200 baud is a different interface from the Repeater binary transport.
- **Wi-Fi:** connect directly to `openHop-Modem-XXXX` for fresh setup, open `http://192.168.4.1`, save network settings, and find the new address through DHCP or that board’s mDNS name. Change the fresh HTTP password and configure the TCP token if enforced. Modem HTTP credentials, TCP token and Repeater dashboard credentials are independent.
- **Ethernet:** check link and lease/static settings. The RAK4631 Ethernet build has no mDNS. Use its actual address. P4 Nano prefers linked Ethernet at startup and otherwise falls back to Wi-Fi. EtherMesh is wired-only in the audited build.
- **Host:** use the matching Repeater backend and verify handshake. The modem’s HTTP **`GET /api/stats`** is an independent diagnostic on supported network builds. Optional modem health sensor or GPS polling requires separate HTTP setup. A working browser page is insufficient evidence for packet transport.

Keep management and binary TCP on a trusted segment. Neither HTTP Basic nor the TCP token is TLS. Verify enforcement against the running board. The audited EtherMesh startup passes an empty TCP token even if one is saved. Restrict network reachability independently. A VPN address can still fail firmware source filtering (for example direct CGNAT-range Tailscale source IPs). Verify approved LAN/VPN routing from the Repeater process.

## Recover in the smallest safe step

- **No port or garbled logs:** check power/data cable, correct connector, permission, exclusive port and bootloader re-enumeration. Use the release’s debug port and read-only startup logs after an approved normal reboot. A missing console message does not establish flash failure.
- **Wi-Fi vanished:** restore AP and DHCP, allow the retry/backoff cycle, and check changed leases. The audited firmware opens the setup AP for an initial connection failure. An outage after successful association in the same boot just retries. If needed, plan a normal reboot to re-enter the initial-failure path. A factory-reset button hold clears settings on implementing boards.
- **Routed LAN intermittently unreachable:** distinguish accepted DHCP lease from offered options. On supporting ESP32 DHCP builds, option 121 wins over 249. Classless routes can replace the ordinary default route. Read authenticated `GET /api/network` for installed routes when supported, then check return path, firewall and source policy. Static IP and nRF52 W5100S use different handling.
- **Update interrupted:** use the verified local recovery route and previous compatible artifact. Keep modem provisioning details available for a deliberate full reinstall. Reconfirm the host handshake and RF behavior before returning the deployed unit to service.

See [tagged manual install](https://github.com/openhop-dev/openhop_modem/blob/v1.4.2/INSTALL.md), [flasher](https://docs.openhop.dev/projects/openhop-modem/flasher/), [device setup](https://docs.openhop.dev/projects/openhop-modem/device-setup/), [modem API](https://docs.openhop.dev/projects/openhop-modem/api/).
