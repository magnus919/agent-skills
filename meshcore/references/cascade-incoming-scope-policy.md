# Cascade per-channel incoming scope policy

On a generalized KeyMind Cascade Repeater, compose `flood.rule` rows to restrict a channel to specific **incoming** regions. Identify the running binary and board with `ver` and the artifact metadata. Confirm the rule engine is available with `get flood.rule`. Check the grammar at that binary's source revision. Compact profiles can have different filtering support. [Maintainer's example in issue #43](https://github.com/mikecarper/MeshCore/issues/43#issuecomment-7474905097) · [Flood filtering reference](https://mikecarper.github.io/MeshCore/flood_filtering/)

## On a build with single-region matches

For authenticated `#bot` group text and group data, allow a configured, flood-allowed RDU scope past the channel-specific catch-all. Leave other channels to the existing policy. On a test radio, substitute the approved scope, two free slots and a pair of priorities from the live table. On a remote live repeater, start with readback and an agreed rollback path.

```text
set flood.rule.<allow-slot> type=any channel=#bot in=region:RDU priority=200 stop
set flood.rule.<drop-slot> type=any channel=#bot priority=199 drop
```

- Add one `in=region:<name>` exception row per intended region. The rule uses the original incoming configured region before rewriting. `channel=#bot` authenticates packets using the channel key. For a private channel with a custom key, use the matching key through the supported local interface and redact it from recorded commands. The catch-all matches the same channel and includes unscoped and other-region floods.
- Higher numeric priority runs first. Put existing matching flood-rule restrictions that must still apply, such as drop, rate, rewrite or retry rows, **above** the scope exception. Keep the catch-all below it. At equal priorities the firmware uses channel matcher specificity and then slot order, so use distinct priorities for the exception and catch-all. An existing earlier `stop` can hide the catch-all entirely. Inspect the actual order for both allowed and excluded packets.
- A matching `stop` trims later rule matches. Higher-order rules still apply, as do separate forwarding gates such as `repeat`, battery policy, applicable hop limits, region checks and moderation. The aliases `allow` and `forward` perform the same stop action. If an existing `stop` shadows the new filter, or a required lower rule cannot be moved without changing policy, the pair needs a redesign. Claim the ordering tradeoff precisely.
- `flood.channel.scope.require` can require an incoming flood-allowed region for an authenticated channel. On the checked builds it accepts any allowed region, so it cannot by itself enforce RDU when another region is allowed. A `scope=` action rewrites the outgoing scope. The `in=` condition examines what was received. Changing the global wildcard or region policy could affect unscoped Public and ham-channel traffic.

The single-region syntax is present in the 1.18.0.2 source `a723af94` and the 1.19.0.1 consolidated source `d63a64a0`. [Pinned matcher and stop code](https://github.com/mikecarper/MeshCore/blob/a723af94ed7d8036329fb1f57637e6a009864752/examples/simple_repeater/MyMesh.cpp#L8114-L8317) · [1.19.0.1 rule grammar](https://github.com/mikecarper/MeshCore/blob/d63a64a0e78b73d9cebd18dea7265203cf554960/docs/flood_filtering.md)

## On a build with negated region lists

Cascade source commit `5518bdb8` adds comma-separated incoming region lists and negation. The 1.19.0.1 consolidated release checked at `d63a64a0` and 1.19.0.2 Preview 3 checked at `1a6e5376` predate this grammar. Confirm that the actual build includes the change before using it. A rejected setter on an older build is a capability difference. For RDU only, use one named region. For multiple approved regions, use a comma-separated list.

```text
set flood.rule.<slot> type=any channel=#bot in=!region:RDU drop
```

This matches authenticated `#bot` arriving unscoped or outside the allowed named region, including an unknown or flood-denied scope. The in-list packets continue through the ordinary rule table. An earlier matching `stop` can still suppress the drop, so place it above any such stops while preserving the priorities of unrelated rules. Every configured name must resolve at set time, and stored names plus separators can use up to 31 bytes. Remove list or negation rules before downgrading to firmware that lacks their format. [Region-list change](https://github.com/mikecarper/MeshCore/commit/5518bdb8f781a5d2ff8ddf40b62866ed960b20ac) · [Pinned syntax and downgrade notes](https://github.com/mikecarper/MeshCore/blob/5518bdb8f781a5d2ff8ddf40b62866ed960b20ac/docs/flood_filtering.md#L628-L680)

## Read back and prove the policy

1. Save `ver`, the current region permissions, wildcard behavior, `get flood.channel.scope.require`, existing scope rewrites, and the full ordered `get flood.rule` output. Check the numbered slots and keep the saved setters or exact previous state for rollback. Keep a local or otherwise independent admin path available. Confirm target, scope and rollback before changing live state.
2. On an accessible canary, install the exception row before the catch-all on older firmware. Read back each row by slot before proceeding. Exercise authenticated group text **and** group data for the allowed region, a different flood-allowed region and an unscoped send. Include an unknown or denied scope when feasible. Verify Public and local ham traffic still follow their original policy. Use distinct test messages, inspect the intended downstream path, and retain proof that an allowed packet still obeys an existing restriction. A local MQTT observation proves reception and can exist even for a dropped packet.
3. On failure, restore the exact slot state. For newly allocated slots in the two-rule method, remove the catch-all first with `del flood.rule.<drop-slot>`, then remove the exceptions. Read back and repeat the scope and unaffected-channel tests. Verify saved settings after an approved reboot where persistence matters.

Before escalating a suspected firmware gap, reproduce the policy with the installed build's native controls, including combinations and their ordering. If a constraint remains, record the requested behavior, exact build, relevant settings and rule trace, expected pass/drop cases, and the unsupported syntax or reproduced failure. Search upstream for an existing answer or change before filing. The practical restriction in #43 is implementable with the older rule engine; the remaining tradeoff is the masking of lower-order rules when `stop` is used.

## Verification evidence

Host checks compiled the production CLI setter and match evaluator from `a723af94` and `5518bdb8` with stubbed channel authentication and incoming-region lookup. At the older pin, the authorized-region stop excluded the catch-all and the lower rate row but retained the higher rate row. Other-region and unscoped text and data matched the catch-all. At the newer pin, the upstream fixture checked list readback, in-list rate matching, and out-of-list matching for text and data. Both fixtures passed with a macOS Clang invocation without sanitizers. These results cover parsing and rule selection. Field forwarding and the live repeater's existing rule order still require readback and a canary test. [Newer upstream host fixture](https://github.com/mikecarper/MeshCore/blob/5518bdb8f781a5d2ff8ddf40b62866ed960b20ac/test/test_flood_rule_cli.py)
