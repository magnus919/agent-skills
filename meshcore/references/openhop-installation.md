# Install and commission openHop Repeater

openHop Repeater is a Python host application using openHop Core. **openHop Modem** is firmware that gives the host access to a supported radio. Flashing a modem changes the device’s role. A Heltec or RAK board flashed with only the modem image needs a running host for MeshCore forwarding. For a standalone MCU or solar repeater without a host, check the standard MeshCore or KeyMind Cascade routes instead.

## Pick the host and radio path

| Path | Set up and verify |
|---|---|
| Native APT/systemd Linux with Python 3.10+ and Git | Good fit for direct GPIO/SPI or a locally managed host. Use the upstream managed installer. |
| Docker/Compose | Use an upstream host image and record its digest. Persist both `/etc/openhop_repeater` and `/var/lib/openhop_repeater`; use an explicit private dashboard binding and deliberate device mappings. |
| Proxmox LXC | Use upstream LXC procedure if appropriate for the host. Review privilege and device passthrough first. Passing the USB bus does not expose the tty character device; test from inside the guest. |
| Home Assistant add-on or Unraid | Use that platform’s packaging and update channel. Confirm the container’s device access, network access and persistent appdata. A Home Assistant integration connects to an existing Repeater service. |
| `sx1262` | Enable SPI on the Linux host. Use exact SX1262 wiring/preset for chip select, reset, busy, IRQ and RF controls. Check device node and service-user GPIO access. |
| `sx1262_ch341` | Use the correct USB-to-SPI adapter, wiring, USB access and, where applicable, a specific adapter selector. Test from the actual service/container context. |
| `kiss` | Match the modem’s KISS firmware and serial settings. Its RF and medium-access behavior depend on modem firmware. |
| `modem_usb` | Flash a USB-packet-capable openHop Modem and select its actual tty. Prefer a stable by-id path on the host. |
| `modem_tcp` | Flash a network-capable openHop Modem. Use its actual LAN address, configured TCP port (normally 5055) and matching token where enforced. |
| `null` | Host-only diagnostics. Use `radio_type: null` with an empty list of active radios and `repeater.mode: no_tx` in an isolated diagnostic copy. |

For a **fresh native install**, after selecting a published tag and inspecting that revision’s script, the upstream entry point is:

```sh
git clone --branch 1.1.5 --single-branch https://github.com/openhop-dev/openhop_repeater.git
cd openhop_repeater
sudo bash ./manage.sh install
```

The example pins the research baseline. Check the [release inventory](openhop-source-and-releases.md) for version selection. The managed installer provisions a service, Python environment, service account, configuration and data paths, and applicable helper components. Use the authenticated dashboard or version-matched config for USB/TCP and RF Fabric. The terminal radio helper is limited to selected legacy/single-radio paths.

## Commission in order

1. Record host/image, Core, board, modem tag, RF parameters, and the previous configuration and identity. If preserving a firmware identity, use the tagged Repeater conversion procedure and privately verify the expected public key. Keep the original offline during cutover and restore tests.
2. Use independent local or protected LAN access. For deliberate RF silence during bench setup, use `repeater.mode: no_tx` before connecting an active radio or start in an isolated host-only setup. Confirm the loaded mode before exposure. `monitor` stops repeating but can still transmit locally originated companion/tenant traffic.
3. Inspect service/container status and startup logs. For native systemd, use `systemctl status openhop-repeater` and `journalctl -u openhop-repeater -b --no-pager -n 100`. Open the configured dashboard (default port 8000) via a trusted management path. Complete `/setup` if new; subsequent visits redirect to `/login`. Set strong dashboard credentials and handle mesh admin and modem credentials separately.
4. Under **System → Configuration → Radio → Radio Hardware**, configure the correct backend. A USB transport typically uses `modem_usb.port` and `modem_usb.baudrate` (921600 in the tagged example). KISS uses its own settings, including `kiss.baud_rate`. Map a USB character device to a predictable container-side path when needed. For TCP, check connectivity from the actual host/guest and the firmware-level handshake as separate tests. Restart after transport or radio membership changes.
5. Read back frequency, bandwidth, spreading factor, coding rate, preamble, power and MeshCore sync word `0x12`. Match local air parameters and legal operating constraints. Review region keys and forwarding intent before enabling TX.
6. Observe a known compatible transmission and confirm received packet attribution. With owner approval and a suitable test window, verify a known end-to-end relay and permitted management reply. Check expected public key and receiving peers; verify MQTT separately if configured. Use the [commissioning record](../assets/openhop-repeater-change-record.md). Stop at the first failing boundary.

## Update and recover without losing the node

- Dashboard **Export Settings** is a redacted config export. **Full Backup** is a sensitive config export; it may contain configured key material and credentials in plaintext. **Export Identity Key** covers the primary repeater. Preserve external key files, region/ACL/history state, policy, plugin state and custom paths separately. Keep native config/data and the equivalent persistent mounts for containers.
- Quiesce the service or use a consistent storage backup, preserving ownership and permissions. Test restore on a private host in `no_tx` or with no hardware. Save the previous image/commit, dependency revisions and version-matched restore procedure. Confirm public identity, policy and storage before resuming traffic. An import merges supplied config sections and can require restart.
- Use the managed native updater or tagged `manage.sh upgrade` on the intended checked-out source. The script does not fetch source for you. Older pyMC installs and hosts lacking the update helper need the upstream migration/provisioning path. Read the tagged instructions before changing versions.
- For containers, pull and recreate at the intended digest with the same persistent mounts and mappings. For managed wrappers, use their UI/package channels. A restart of the existing image is insufficient. Preserve failed state for diagnosis and restore the paired previous software and snapshot if a state migration prevents recovery.
- For modem firmware, follow the separate [flash and recovery guide](openhop-modem-firmware.md). Upgrade one layer at a time where supported and retest host → modem → RF → observer.

Sources: [installation](https://docs.openhop.dev/projects/openhop-repeater/installation/), [Docker](https://docs.openhop.dev/projects/openhop-repeater/docker/), [Proxmox](https://docs.openhop.dev/projects/openhop-repeater/proxmox-lxc/), [Home Assistant add-on](https://docs.openhop.dev/projects/openhop-ha-addon/installation/), [Unraid](https://docs.openhop.dev/projects/openhop-unraid/installation/), [identity management](https://docs.openhop.dev/projects/openhop-repeater/identity-management/), [persistent backups](https://docs.openhop.dev/projects/openhop-repeater/backup-and-updates/).
