# MeshCore activation probes

These prompts review routing. They are not output-quality evals or a record of model activation results.

| Prompt | Expected routing |
|---|---|
| I have a Heltec V3 and an Android phone. Which MeshCore firmware should I install first? | MeshCore, first setup |
| Why did 2-byte MeshCore paths stop crossing a v1.13 Repeater? | MeshCore, routing and releases |
| Which firmware added Repeater telemetry subscriptions? | MeshCore, role release lookup |
| I want to build the battery telemetry example for a Heltec V3. | MeshCore, Sensor development |
| My meshcore-packet-capture feed works but CoreScope Live has stopped moving. | MeshCore, capture and CoreScope operations |
| Which KeyMind Cascade image should I put on this RAK4631 repeater before enabling LoRa OTA? | MeshCore, Cascade install and updates |
| Can Cascade repeat #bot only from RDU without blocking unscoped Public? | MeshCore, Cascade incoming scope policy |
| Why does my Cascade repeater miss commands when Radio2 is receive-only? | MeshCore, Cascade operations and release-specific reply rules |
| Which Cascade download was the Heltec V4 OLED RX Quiet preview? | MeshCore, Cascade releases |
| Can I flash a Heltec V4 with openHop to run a solar repeater by itself? | MeshCore, openHop host role and modem installation |
| My openHop RAK4631 Ethernet modem offers Bluetooth DFU. Which ZIP is for the phone? | MeshCore, openHop modem firmware and release assets |
| How do I move an openHop Repeater to a new Proxmox host while keeping the same key? | MeshCore, openHop deployment and recovery |
| Can three openHop radios repeat every packet onto both other sectors? | MeshCore, openHop RF Fabric egress selection |
| Why is my openHop radio forwarding a region I thought I denied, even with a Drop rule? | MeshCore, openHop region/policy and forwarding diagnostics |
| How do I tune openHop CAD without missing real packets? | MeshCore, openHop measured RF tuning |
| How should I configure a Meshtastic MQTT uplink? | MeshCore activation is out of scope |
| How do I bias an ADC input on an arbitrary ESP32 board? | Electronics or ESP32, without MeshCore-specific routing |
| How do I add a user to a broker that serves my unrelated app? | Broker operations outside MeshCore |
