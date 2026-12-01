# Verify agent access after a person leaves

Use this drill when an organizational agent must keep doing approved work
while losing access delegated by a departing employee. [AI governance](../../ai-governance/references/agent-estate-reconciliation.md)
owns the sponsor succession and grant decision. The runtime operator verifies
what changes at dispatch and at the downstream service.

## Prepare the drill

Use isolated test accounts and synthetic records. An organizational support
agent scans a team queue on a schedule and looks up private inbox items on
request. Record the expected bindings before changing access.

| Role or path | Drill record |
| --- | --- |
| Accountable business sponsor | Departing sponsor delegates no runtime access by virtue of sponsorship. Record an eligible successor and acceptance of responsibility. |
| Technical administrator | Runtime operator controls recovery and collects receipts. Remove the departing user's administrative access separately from connector access. |
| Scheduled queue scan | The scheduler requests a scan using the same organization-managed workload principal and scoped team-queue grant before and after handover. |
| Interactive inbox and queued wake | The current user grant binds the original requester, inbox action and resource to the delegated connector principal. Preserve that binding across queueing and recheck it at dispatch. |
| No eligible successor | Hold scheduled and interactive dispatch at the cutoff. The accountable business function owns recovery and sets a review deadline. Keep only separately authorized access needed to reconcile prior effects. |

## Exercise each path

1. Capture a successful scheduled run and its downstream receipt before
   offboarding. Queue a delegated operation and inventory the affected
   sessions and in-flight attempts.
2. Record sponsor succession or a hold. Remove the departing user's admin
   role, revoke the affected delegation, and terminate residual connector
   sessions. Verify propagation at the downstream service.
3. Run the scheduled path again and compare the effective principal, action,
   resource, and result with the baseline. Attempt the interactive lookup and
   release the queued wake. Both should stop before a downstream effect.
   Hold the route if it has no current grant. Switching to the workload
   principal would require its own authorized decision.
4. Match in-flight attempts against independent downstream receipts. Record
   a confirmed effect once. Hold and escalate unknown effects to the runtime
   operator. A missing receipt supplies no basis to replay the action.

For each attempt record the attempt ID, requester, actor, delegated subject
when present, grant or approval reference, action and target, policy
revision, and observed outcome. Identify the connector principal where
dispatch occurred. For a held attempt, record the requested binding and the
absence of a downstream effect. Keep credential values out of the evidence.

## Run the offline fixture

From the repository root:

```sh
python3 agent-production-operations/scripts/test_offboarding_drill.py -v
```

The standard-library fixture checks continuity under the original workload
principal, denial of both delegated entry points, rejection of a residual
session at the simulated connector, reconciliation of one committed and one
unresolved effect, and hold when no successor is available. Its receipts and
connector effects are synthetic. Production verification needs corresponding
observations from the deployed runtime, identity provider and downstream
service, including propagation timing.

The [organizational agent research brief](../../docs/research/grok-bot-agent-identity/README.md#the-offboarding-drill)
contains the motivating scenario and additional cases.
