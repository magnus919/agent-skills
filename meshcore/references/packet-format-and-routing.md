# On-air packets and routing

Baseline for implementation claims is firmware v1.19.0 at `a2921870ce519bc05db29e1a8aa6d717ba19624c`. Check the actual upstream revision and tool envelope before interpreting a sample. [Packet format](https://docs.meshcore.io/packet_format/) · [Payload formats](https://docs.meshcore.io/payloads/) · [Pinned parser](https://github.com/meshcore-dev/MeshCore/blob/a2921870ce519bc05db29e1a8aa6d717ba19624c/src/Dispatcher.cpp) · [Pinned constants](https://github.com/meshcore-dev/MeshCore/blob/a2921870ce519bc05db29e1a8aa6d717ba19624c/src/Packet.h)

## Decode an observation

1. Get the raw MeshCore payload from the reported capture interface. Keep its observer, time, reception direction, and separately recorded SNR/RSSI. Strip the host or MQTT envelope before parsing the RF header.
2. Read one header byte. Route is `header & 0x03`, payload type is `(header >> 2) & 0x0f`, and payload version is `header >> 6`. Route 0 is transport flood, 1 is ordinary flood, 2 is ordinary direct, and 3 is transport direct. Only routes 0 and 3 carry the four-byte transport-code field before path metadata. Raw version code 0 is the implemented v1 payload format at this pin.
3. Read the path metadata byte. Its low six bits are hop count. Its high two bits plus one give prefix width, with code 3 reserved. The path occupies count times width bytes, subject to the 64-byte path cap. Validate all available lengths before reading fields. Treat 184 bytes as the implementation's packet payload buffer bound and apply type-specific and transport/RF limits separately.
4. Decode the remaining byte slice using the payload type and the correct version. Treat unsupported codes, insufficient bytes and impossible paths as explicit parse failures. Use public or authorized keys for decryption. A successful header parse alone says nothing about payload validity or delivery.

A synthetic outer header `15 42 12 34 ab cd` represents a v1 group-text flood header with two 2-byte path prefixes, `1234` and `abcd`, followed by zero bytes of payload in this fixture. It exercises path arithmetic only. A real group-text message needs its proper authenticated payload. The host frame `3c 02 00 16 03` belongs to a different interface. [Host interfaces](companion-and-host-interfaces.md)

## Interpret type and path

| Evidence | Interpretation |
|---|---|
| ADVERT | Signed identity announcement with role/name and optional position fields. Verify signature and identity at the relevant consumer. A heard advert proves the observed announcement, while coverage and reachability require their own tests. |
| TXT_MSG, REQ, RESPONSE and ANON_REQ | Different direct/contact, request and response flows. Peer messages use the endpoint's authenticated/encrypted payload rules. An observer with a raw capture has no automatic access to those plaintexts. |
| GRP_TXT and GRP_DATA | Group text and datagrams have different payload formats. Documented public keys are widely known, and hashtag-derived keys have a different privacy boundary from an explicitly shared random secret. Follow the upstream allocation rules for app data. |
| ACK | Relate to the relevant send/attempt and accepted ACK format. Delivery confirmation comes from the endpoint protocol and differs from a host submit result, relay capture or human read receipt. |
| PATH and TRACE | PATH can return learned routing information. TRACE has its own path/metrics format. Its fields should be interpreted according to the TRACE workflow and version. |

Flood routing can append eligible forwarders' hashes to the path. The direct header describes remaining forwarding instructions and can shorten as forwarders consume their entries. Treat route type, direction, endpoint evidence and copy observed together. A prefix identifies candidates in a region/population. Check width and multiple observations before assigning an identity. A repeater in an observed path is not established as the current or last transmitter without corresponding evidence. [Pinned routing implementation](https://github.com/meshcore-dev/MeshCore/blob/a2921870ce519bc05db29e1a8aa6d717ba19624c/src/Mesh.cpp) · [CoreScope interpretation](corescope-monitoring.md)

Transport-scoped traffic includes scope-derived codes. Apply role forwarding policy and actual configured region state. A scope and a group encryption key solve different problems. v1.19 adds Scope 0 policy changes, so read the [release history](release-history.md) when interpreting mixed fleets. Confirm who emitted each copy before attributing signal measurements. Use `release-history.md` for multibyte path support and ACK version floors. [Region configuration](https://docs.meshcore.io/cli_commands/#region-management-v110) · [Firmware types and paths FAQ](https://docs.meshcore.io/faq/)
