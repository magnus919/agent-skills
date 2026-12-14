# Who may change a decision pipeline?

Separate permissions even when one model plays multiple roles. A new prompt alone cannot isolate credentials or provide independent evidence.

| Actor | May produce | Must not control |
|---|---|---|
| Builder | Decision specification, data scope, cost proposal, known failure examples | Approval of its own consequential changes |
| Worker | One typed proposal per task, source references, uncertainty and failure status | Publication credentials, changes to the task roster or policy |
| Optimizer | Versioned alternatives within a preapproved search space | Hidden answers, evaluator changes or production promotion |
| Independent verifier | Replay evidence and disposition against frozen criteria | Retroactive relaxation of failed criteria |

Assign the decision owner responsibility for budgets, exceptions and promotion. Give every dispatch a run ID, input digest, contract revision, deadline, spend reservation and destination. Reject stale results. Preserve failed attempts and reconcile reservations on cancellation. When one actor fills several roles, require an isolated checker and separately authorized approval for consequential changes.

Example — an optimizer proposes skipping uncertain cases. Compare the returned roster with the original before computing quality. Quarantine omissions and route any proposed scope change to the owner as a new experiment. Stop dispatch when the budget cannot cover checking. Resume only after the owner approves a new envelope and outstanding work is reconciled.

Restrict publication to a separate authorized publisher. Remove publish permissions from worker and optimizer tokens, including indirect delegation paths. Verify that both are denied even for an approved artifact. Bind the verifier’s disposition to the authorized publisher, destination, environment, scope, immutable candidate digest, input roster and digest of actual input bytes, runtime, policy and evaluator revisions. Require the independent verifier to replay the immutable candidate on protected evaluation inputs before issuing approval. Bind the replay evidence digest and outcome to the disposition. Reject optimizer-only results. Require an explicit positive disposition from an authenticated, currently authorized verifier. Read it from a trusted approval store that denies worker and optimizer writes. Reject forged, revoked, missing or superseded decisions. In one atomic operation with publication, revalidate current verifier authority and the latest unexpired, unrevoked positive decision in the trusted store and match the approved tuple against the actual publisher, destination, environment, scope, artifact, immutable input snapshot and active configuration. Reject missing, expired or mismatched evidence and require fresh verification after any change. Fail closed if this atomic check is unavailable. Race revocation and supersession against commit and verify neither permits a stale publication. Test by substituting a different candidate after review and checking that publication is refused.
