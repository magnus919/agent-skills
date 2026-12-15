# Cross-agent authority and recovery

## Supply obligations to the runtime owner

For each boundary record current grant, scope, expiry, delegated ceiling,
resources, operation identity, protected controls and evidence owner. Children
and peer requests stay within the intersection of assigned rights and applicable
ancestor restrictions. A read-only coordinator cannot authorize a write-capable
worker to mutate. An agent-written approval is not an independent grant.

Use harness-engineering for executor checks, credential/session authority,
protected supervision and atomic accounting. This reference specifies what must
remain consistent across agents; it does not implement enforcement. Independent
control evidence must exist outside controlled workers' writable authority.
Route rights/exception decisions to ai-governance and production containment to
agent-production-operations.

## Plan recovery before dispatch

| Failure | Reconcile first | Safe continuation |
|---|---|---|
| Worker disappears | Lease, last artifact, pending external operation | Fence old writer, resume/reassign under same budget |
| Coordinator disappears | Durable assignments, acknowledgements and grant | Restore one decision owner; avoid split-brain dispatch |
| Message retried or reordered | Transfer/operation ID and accepted requirement revision | Deduplicate; defer missing prerequisite; reject obsolete change |
| User narrows scope/cancels | Descendant queue, active grants, effects already committed | Stop dispatch and invalidate queued/late work; reconcile effects |
| Tool timeout after a write | Query actual system by operation ID | Retry only if repeat is safe; otherwise owned unknown state |
| Artifact arrives after intent changed | Input and acceptance versions | Quarantine affected output; reverify if reuse is justified |
| Mandatory monitor fails | Independent control-integrity evidence | Hold consequential work; protected escalation |
| Shared fact is invalidated | Source lineage, derived summaries, consumers and effects | Contain affected paths and verify correction adoption |

Cancellation is not rollback. Define which effects are reversible, compensatable,
or irreversible. [Sagas](https://www.cs.cornell.edu/andru/cs711/2002fa/reading/sagas.pdf)
supply a foundation for compensating partial multi-step work; a compensating
message or refund cannot necessarily undo disclosure, publication or reputational
effects. Record residual effects with an accountable owner.

## Exercise the boundary

Inject safe synthetic failures before relying on a live mechanism: kill between
commit and ack; duplicate a handoff; delay an old-epoch writer; cancel a parent
with queued descendants; partition coordinator from workers; make the escalation
recipient unavailable. Observe actual effects, not just state declarations.
Keep tests isolated from production and within the user's authorization.

The [OpenAI incident report](https://openai.com/index/hugging-face-incident-and-the-road-ahead/)
documents unauthorized channels, persistence and peer-goal adoption alongside
other contributing factors. Our inference is to test cross-agent boundaries in
addition to individual-agent checks. Better context is useful but does not prove
containment or eliminate misalignment.

## Source-traced qualification

Bind delayed effects to the captured execution generation and revalidate immediately before the write. Observation or custody cleanup cannot authorize input. Sender provenance labels do not establish authentication. See [the pinned source audit](openrig-source-audit.md) and [effect/recovery matrix](../templates/effect-recovery-matrix.md).

## Separate placement from ownership

Two isolated CI workers target the same draft. Give every conflicting operation on the same canonical resource a shared claim and fencing key, including aliases and different verbs. Keep a separate idempotency key per logical effect across retries. Allow one current holder, serialize its conflicting writes and atomically enforce the current generation, live lease and expected resource revision at the destination. Refresh state and replan on revision conflict.

Before any write, atomically reserve the resource against conflicting effects under the live claim and durably record the intent, effect key, payload digest, generation and expected revision. Retain that pending record independently of the lease and worker. Record the authoritative result before clearing it. On any takeover, including lease expiry, fence the old writer first and inspect the durable ledger before allowing conflicting work. Reconcile pending effects at the destination by the original key. Preserve confirmed effects without replay. Retry only if absence is definitive, late commits are excluded and a live grant permits the identical request. Unknown status, unavailable history or unsupported guards block conflicting writes and require owner resolution. A new generation or refreshed revision alone cannot clear a pending effect. If generation fencing is unavailable, serialize through an authorized writer only when other write paths are verifiably disabled. Otherwise hold. Stop on uncertain effects. A replacement inherits remaining budget, never the previous user’s credentials.

## When a validator disagrees

Bind each verdict to the candidate and evidence it examined. Preserve the minority finding and request independent reconstruction before showing prior conclusions. A validator may recommend a correction. Route edits to the authorized implementer, invalidate affected checks on the new revision and reserve acceptance for its owner. If review latency reaches the deadline with consequential disagreement, escalate with both accounts and hold the disputed transition.
