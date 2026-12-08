# Configure and tune a running openHop Repeater

Use the [installed version and source baseline](openhop-source-and-releases.md), an independent management path and a usable backup. Record the intended role and allowed traffic before making a change. Compare the loaded config and observed behavior after applying it.

## Separate what each control governs

| Control | Operational effect |
|---|---|
| `repeater.mode` | `forward` permits relay and locally originated traffic, `monitor` disables relaying while local services can TX, and `no_tx` suppresses all Repeater TX. Use `no_tx` for silent commissioning. |
| `radio`, backend and `radios` | Per-radio physical settings and hardware. A host can push settings to a modem at initialization. Compare requested values with runtime state and modem capability. Verify RF switch, TCXO, PA and region-specific power against the actual board. |
| **Access → Regions/Keys** | Stored transport keys and allow/deny flood policy. Unscoped input is governed by `mesh.unscoped_flood_allow`, with `global_flood_allow` a legacy alias. A scoped ingress flood needs a matching allowed key. A public region name can derive a key. A private region needs shared secret material. |
| `mesh.default_region` | Scopes locally generated floods such as adverts. Replies retain the matched scope when available, and explicit unscoped requests stay unscoped. For an unknown scope, the served region map resolves the default. An unavailable default falls back to unscoped. Direct forwarding is separate from flood policy. |
| **Access → Policies** | Optional ordered rules. First enabled match wins, including **Log Only**. **ALL** and **ANY** combine conditions inside each rule. The default action applies only when nothing matches. **Allow** still leaves hop, duplicate, radio and airtime gates in force. Stored key rotation and policy changes are separate operations. |
| Companion, room, guest/admin and API access | Independent service identities and authorization. Preserve private keys and runtime ACLs, verify the intended role after migration and avoid exposing dashboard/API/companion endpoints publicly. |

To introduce a policy, back up the configured `policy.yaml`, use a narrow condition and retain default Allow. Place a Log Only observation rule deliberately. Because a match is terminal, a broad Log Only above a specific Drop shadows that Drop. Validate the draft, then save and read back the live rule order and outcomes. Confirm matching traffic, unrelated allowed traffic, and admin access. If you lose management over RF, use independent host access to restore the policy and restart if needed. For a channel-specific rule, a short hash is a label with collisions. A message-body matcher needs the correct secret and successful decrypt. Keep exact numeric packet types and consistent path-hash widths. [Traffic policies](https://docs.openhop.dev/projects/openhop-repeater/policies/), [transport keys](https://docs.openhop.dev/projects/openhop-repeater/transport-keys/).

## Choose radio egress deliberately

Configure **Radio → Radio Hardware → Enable multi-radio** only after proving each input works alone. Use distinct hardware endpoints and stable radio IDs. `radios` holds the members and top-level `fabric` holds the selector. Prefer explicit endpoint and RF settings over relying on merged defaults. Save and restart, then verify each running backend.

| Target behavior | RF Fabric selector or option |
|---|---|
| Several receivers, designated transmit antenna | `default` selects the configured default TX radio. |
| Relay back on the ingress radio | `sticky` uses the packet’s ingress in the audited Core, even when another radio receives before TX. |
| Forward between a local channel and backhaul or across two antenna sectors | `bridge` chooses one other member. A and B relay to each other. With A, B, C in order, A→B, B→A, C→A. |
| Relay onto the opposite radio and also on ingress | Exactly two radios, `bridge` plus **Repeat on ingress**. |
| Originate adverts on both members | Exactly two radios, **Originated traffic TX: all**. This is independent of relay fan-out. |

For a two-member local/backhaul deployment, use this selector fragment alongside the existing `radios` entries with IDs `local` and `link`. Each entry needs its own endpoint and air profile. Keep the baseline one-egress behavior until both directions work.

```yaml
fabric:
  default_radio: local
  tx_mode: bridge
  repeat_on_ingress: false
  origin_tx: default
```

Observe both A→B and B→A with known peers, verify each physical transmission and distinguish per-radio outcomes from the node’s single relay total. Separate antennas can still desensitize each other, especially with co-located TX and RX. Check isolation, placement, feed lines and supply, and compare reception during the other radio’s TX. RF Fabric shares packet processing and identity, so each segment still uses normal packet, key, duplicate and hop rules. Remove or disable multi-radio through the supported UI and restart to recover a known-good single-radio setup. [Multi-radio guide](https://docs.openhop.dev/projects/openhop-repeater/multi-radio/), [pinned egress tests](https://github.com/openhop-dev/openhop_repeater/blob/1.1.5/tests/test_per_radio_egress.py).

## Tune from observed traffic

1. Choose a measure such as delivery rate and latency in both directions, and a rollback condition. Log a comparable before/after window with packet counts, CRC errors, drops by reason, RSSI/SNR/noise floor, duty cycle and modem reconnects. Include power, temperature, CPU, disk and interface traffic for remote nodes. Test one control at a time.
2. For weak or asymmetric links, inspect antenna band, placement, cable loss, supply under TX load, interference and full modulation agreement before increasing power. Higher spreading factor or narrower bandwidth lengthens airtime and changes interoperability. Reconcile any change with both ends of the link and local limits.
3. For congestion, review advert intervals, redundant `multi_acks`, flood hop limits, duplicate retention and the measured traffic mix. Keep `mesh.path_hash_mode` interoperable along the path. `repeater.use_score_for_tx` shapes eligible forwarding delay. At the pinned source, configured `score_threshold` alone does not implement packet rejection. The tagged scheduler chooses a delay between zero and five times packet airtime times the factor, then applies score-based shortening when enabled for delays at least 50 ms, and caps the result at five seconds. Compare distributions. For KISS, also inspect modem key-up and CSMA timing.
4. For an idle channel that keeps reporting busy, use a CAD-capable backend. In the dashboard CAD tool, pair a quiet baseline with controlled compatible traffic under approved conditions. Require repeatable detections and no timeouts, then save, restart/read back when required, and measure live LBT behavior. Quiet-only with zero detections is inconclusive. The current dashboard targets the default radio and retains the configured symbol count unless an API caller supplies another. A persistence error can occur after live application. Recheck both. Keep appropriate LBT and duty-cycle controls.
5. For long-term service, set retention and routine log levels, limit verbose debug to a diagnostic window, and turn off unused polls, brokers and optional services. Inspect `rrd_enabled`, `rrd_available` and `metrics_data_source` before attributing missing charts to loss of the SQLite data. Use a consistent backup and planned offline database maintenance.

See [configuration fields](https://docs.openhop.dev/projects/openhop-repeater/config-file/), [performance tuning](https://docs.openhop.dev/projects/openhop-repeater/performance-tuning/), [CAD calibration](https://docs.openhop.dev/projects/openhop-repeater/cad-calibration/), [tagged scheduler](https://github.com/openhop-dev/openhop_repeater/blob/1.1.5/repeater/engine.py).
