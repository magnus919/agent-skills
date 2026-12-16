# Carry a problem through delivery

Before implementation bind the finding to a supported path, affected cohort, baseline numerator and denominator, causal hypothesis, intended effect, minimum exposure, observation window, guardrails and owner. Specify which evidence would disprove the explanation. Agree on recovery criteria and who may schedule observation or roll back. Confirm the target, scope, and rollback path before acting. Read-only discovery may proceed without confirmation.

| Claim | Minimum evidence |
|---|---|
| Implemented and technically tested | Identify the diff separately from applicable test and review evidence on that exact candidate. |
| Merged | Authoritative landed revision, distinguishing queue tree and reviewed head. |
| Deployed | Artifact identity, rollout state and applicable environment. Reuse release-engineering for rebuilt packages. |
| Exposed | Eligible attempts on the deployed path, including flag assignment and cohort. |
| Observed | Healthy path-specific controls, sufficient window and reconciled outcomes. Verify the affected emission path with site-reliability-engineering. |
| Effective | Prespecified improvement with acceptable guardrails and evidence distinguishing the intervention from credible alternatives, such as a valid controlled comparison. If a concurrent release could explain the result, report target attainment with attribution unresolved. |
| Durable | Comparable later window supports persistence. |

Example: saved-address edits caused checkout failures. A corrected transition passes tests and lands, but the release flag is off. Record delivered scope and zero exposure separately. After enablement, compare errors per eligible edit and checkout completion against matched baseline. A silent monitor with no edits cannot settle the finding. A synthetic client can verify the transition without proving production benefit (see verification-methodology).

Return technical status and outcome status independently. Hand missing evidence to a named owner with a deadline, next permitted observation and escalation path. Without authority, propose monitoring only. At timeout mark only unresolved claims inconclusive. Preserve confirmed harm and prior decisions. Route to product-lifecycle-learning. If sufficient evidence rules out the target or confirms unacceptable guardrail harm, record the missed outcome and reopen analysis without presuming which change caused it. When a reduction target is achieved with acceptable guardrails, record residual harm separately for owner review. Require elimination only where specified. Escalate critical risks regardless of the aggregate result.
