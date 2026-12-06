# Cascade repeater change record

Copy for one repeater or one matched canary profile. Keep passwords, private keys, Wi-Fi and MQTT credentials out of this record. Use redacted output when sharing it.

## Target and recovery

| Field | Before | Intended | Observed after reboot |
|---|---|---|---|
| Site, operator, exact board/revision, MCU, radio, display, installed storage | | | |
| Firmware string, role/target ID, source revision, capabilities | | | |
| Local bootloader version and live partition/storage layout | | | |
| Public identity and location disclosure policy | | | |
| Primary and secondary RF tuples, preambles, TX policy, power | | | |
| Regions, forwarding, adverts, retry preset/overrides, filter rules | | | |
| CPU sleep, RXPS, power schedule, bridges and observer output | | | |
| Admin, local recovery access and available fallback | | | |

- Change, approver and maintenance window:
- Artifact filename, release URL, SHA-256, package type, delta base hash if applicable:
- Last known good app, layout or bootloader recovery, where the protected backup lives:
- Rollback trigger and person who can reach the device:

## Test results

| Check | Method or sample | Baseline | Candidate |
|---|---|---|---|
| Active image, identity and settings after reboot | Local readback | | |
| Authorized admin login and repeated CLI replies | One known nearby Companion, then intended path | | |
| Direct delivery and scoped flood delivery | Known endpoints and expected relay | | |
| Observer ingest and RF evidence | Counter delta, representative capture and receiver confirmation | | |
| Added setting or OTA result | One change, controlled conditions and matching release | | |
| Link and power comparison if tuning | Posted/success count, latency, airtime/queue, measured current | | |

Record test duration, RF tuples and distance, equipment and power supply, and check whether deployment prerequisites match the tested board. Document the first failing boundary, measured evidence, and restore result. For a W12, RAK or Heltec preview, record the hardware-specific reason for using it and the tested exit condition before extending the rollout.
