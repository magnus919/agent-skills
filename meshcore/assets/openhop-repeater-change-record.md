# openHop repeater commissioning and change record

| Item | Record |
|---|---|
| Site, maintainer, change window, recovery access | |
| Host OS or wrapper, Repeater tag/commit or image digest, resolved Core version | |
| Current and proposed modem board revision, environment, transport, tag and asset SHA-256 | |
| Physical bootloader, flash type, compatibility check and local recovery sequence | |
| Public repeater key before and after, intended forwarding mode | |
| Per-radio ID, endpoint reference, antenna, RF tuple, power and network segment | |
| Expected ingress → egress pairs, scoped/unscoped policy and authorized admin test | |
| Backup reference for config, policy, external keys, database, plugins and modem settings | |
| Previous host artifact and modem artifact, compatible restore steps, rollback trigger | |
| Baseline and after-change traffic window, RX/TX, retries, drops, reconnects and resource use | |
| Observed service, modem handshake and matched RF packets per direction | |
| Optional MQTT topic/format, timestamp and downstream receipt | |
| Restore rehearsal result, open issues and owner | |

Keep credential, key and backup bytes out of this record. Use references to protected storage. Record cases as observed, failed or pending, with timestamps and the first failing boundary.
