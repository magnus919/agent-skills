# Verify withdrawal of a derived association

A shared directory links a support case to a restricted program. A user who can see the case but lacks program access might infer membership from a label, related-result count or cached recommendation even after the direct link disappears. Test with synthetic matched cases and authorized test accounts.

Use the [data-flow map](../templates/data-flow-and-access-map.md) to record the purpose, tenant, role, owner, retention rule and lineage for each copy. Distinguish immediate loss of access from a deletion request with its own authorized scope and deadline.

| Copy | Challenge after revocation | Evidence for closure |
|---|---|---|
| Directory and search index | Query both directions as a previously permitted role, another tenant and an authorized control | No restricted label, suggestion or distinguishing count is exposed to excluded callers. The control still works |
| Trace and export | Inspect minimized telemetry, destination access and previously issued download links | Record expiry or denial and the receiving owner's disposal evidence where required |
| Cache and shared lesson | Replay a stale suggestion in a warm session and after refresh | Confirm the relationship cannot be reconstructed from the derived advice. Verify the new policy at use |
| Backup and downstream replica | Rehearse restore in isolation under current policy | Reapply required removals before serving. Record delayed expiry and residual risk |

Retain only scoped test IDs, policy and publication revisions, test time, outcome and restricted evidence pointers. Avoid logging the sensitive pair itself. [OpenTelemetry guidance](https://opentelemetry.io/docs/security/handling-sensitive-data/) describes telemetry minimization and filtering. Filtering one span cannot retract earlier exports.

If an offline recipient cannot supply a readback, report that destination as unverified with an owner, deadline and containment action. Never claim full deletion from an origin-only check. Record approved retention exceptions separately and escalate unresolved obligations for interpretation.
