# Operate and troubleshoot a MeshCore network

Record a UTC window, public node identifiers, role release and board, topology, region rule, radio parameters, observer position and counters before changing settings. Reports can be incomplete when collection starts after an incident or a relay is only heard by remote observers. Compare one change at a time.

For a KeyMind Cascade repeater, use the [fork-specific operational reference](cascade-operations.md) for retries, flood rules, Radio2, power, and observer behavior.

## Role checks

| Scope | Check and success evidence |
|---|---|
| Companion | Check client connection separately from RF. Confirm matching channels and keys at authorized endpoints, contact freshness and learned route. A bidirectional test and observed end-to-end receipt are stronger than a single send result. Companion client-repeat/off-grid mode is version and build dependent. |
| Repeater | Secure administration, confirm supported antenna and reliable power/placement, match local RF parameters, check repeat flag, region rules, forwarding stats and hop/version policy. Compare zero-hop neighbor evidence with one authorized relayed test. A displayed prefix is only a candidate where keys collide. |
| Room Server | Separate admin authentication from room guest/client access. Verify access permissions, posting state, server clock and a real test post and retrieval from an authorized client. A room is a server endpoint. Channel membership elsewhere has separate keys and behavior. |
| Sensor | Check actual telemetry support, permissions, client parser, request or push behavior, timestamps, units and stale/missing readings on the receiving client. See [sensor development](sensor-node-development.md). |

## Readback and control

On builds implementing the server/common CLI, start with supported readbacks for firmware, name, radio, power, counters and relevant policy. Common examples include `ver`, `get name`, `get radio`, local serial `stats-radio`, local serial `stats-packets`, and bare `region` on applicable firmware. Compare the exact role/version against the CLI reference. The Companion text CLI is separately versioned and can be transported by a client. Keep local wired recovery available during remote changes. [Server CLI](https://docs.meshcore.io/cli_commands/) · [Companion CLI](https://docs.meshcore.io/companion_cli/) · [Release history](release-history.md)

- Compare frequency, bandwidth, spreading factor and coding rate on every relevant device. The radio frontend, antenna, terrain, power stability and congestion can dominate results. Use the network's agreed radio policy and authorized operating parameters. Avoid increasing transmit power, airtime or flood reach as a default diagnostic.
- Separate a **channel** for group addressing/keys from a **scope** for regional transport policy. Record the current region tree, allow/deny state and default before changing anything. An unsupported or excluded scope can look like an RF outage. Read the resulting tree before persisting it. A multi-operation region command can apply earlier elements before reporting an error.
- On mixed firmware, check the entire relay path before increasing path hash size. v1.14 introduced multibyte support. Changing a repeater's advert path hash policy affects its originated adverts as documented and does not rewrite other nodes' packet widths. Use the packet evidence before attributing a collision or misroute.
- Treat receive signal as measured at one observer on the incoming link. Compare a stable observer/radio set, packet samples and timestamps. Retain which node sent the last RF copy. Use the [CoreScope signal workflows](corescope-monitoring.md) where the capture path exists.
- Bounded first checks for a coverage gap are a known near-field exchange, an authorized zero-hop observation, and then a known path through the target infrastructure. Separate missing transmit evidence, packet reception, relay forwarding, endpoint acceptance, and app display. If the RF path fails after an upgrade, check the release-specific default changes before tuning.
- Back up the role's identity and settings before upgrading or erasing. Start on one recoverable node, verify radio, storage/configuration, identity, peer exchange and intended forwarding before rolling to the rest of a mixed fleet. Record rollback compatibility around v1.17 JSON config and later settings changes. Use source-specific power diagnostics on supported nRF52 builds. [nRF52 power guide](https://docs.meshcore.io/nrf52_power_management/) · [Operational FAQ](https://docs.meshcore.io/faq/)

End a diagnostic pass with the first failing boundary, the before/after evidence and any unavailable hardware or observer evidence. For ongoing RF changes, compare counters and outcome of the same endpoint test before broadening rollout.
