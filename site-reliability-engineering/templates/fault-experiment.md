# Bounded fault experiment

Default to design only. Confirm the target, scope, and rollback path before acting. Read-only discovery may proceed without confirmation.

## Before the run

- Decision owner, observer and restoration owner with authority to stop
- User promise, eligible operation, wrong outcome and independent observation
- Candidate revision, configuration, baseline interval, user-facing measure and normal range
- Disposable target and synthetic inputs, isolation evidence, excluded dependencies and allowed effects
- Authorization reference, expiry, permitted fault and separate approval for any shared or production impact
- Maximum duration, affected operations, resource and cost caps, abort thresholds and safe restoration procedure
- Expected fault witness at the target, recovery prerequisites, recovery clock start and justified deadline if available

Ring-fence cleanup capacity and cost before starting. Exclude this reserve from the exploration budget, including on retries. Abort exploration before any reserve is consumed. Reserve time to remove the fault and verify restoration before expiry. Set a latest start for rollback using the rehearsed duration plus margin. Require independent cleanup authority through verified restoration or a preauthorized automatic rollback with an authorized responder for overruns. Never start if expiry could strand the fault.

Missing authority, missing isolation or an untested restoration path leaves a plan only. A diagnosis request does not authorize mutation. Keep host administration, external traffic and paid workloads outside the experiment unless specifically granted.

## During and after

Record the last healthy observation, requested perturbation, actual exposure and affected histories with timestamps. Abort on boundary breach, monitoring loss, threshold crossing, the rollback cutoff, early revocation or exhausted budget. Stop new work, use the still-authorized cleanup path to remove the fault safely and have the owner verify restoration. Escalate unresolved effects with evidence instead of continuing.

Report separately whether the fault reached the target, whether the promise held during exposure and whether the system recovered. A completed injector command cannot demonstrate exposure. Missing exposure leaves the claim unexercised. Missing observations leave it unresolved. Record readiness separately. Use the clock origin defined by the objective, including restoration time when measured from disruption. Without a justified recovery deadline record the elapsed observation and pending work. The experiment duration is not a service objective.

Before final verification, drain or cancel in-flight requests, restarts and retries. Fence delayed effects and reconcile pending outcomes. If quiescence cannot be demonstrated, withhold sign-off and escalate. Verify the restored configuration, user-facing measure over the agreed window, backlog and durable effects against independent records. Record residual uncertainty, cleanup evidence and owner sign-off. Preserve a counterexample even if recovery succeeds.

## Worked design

In a disposable checkout simulator, the baseline is ten funded operations with ten unique settlements. Reserve a separate fixture slot and capacity for ten recovery operations and reconciliation outside the exploration allowance. Permit one lost reply after commit for one synthetic operation, one restart and a single retry. Cap the exercise at one minute with no external traffic. Suppose the fixture owner has rehearsed removal and verification in 15 seconds and holds cleanup authority through restoration. Reserve 5 more seconds for margin. Start rollback by second 40 even if a restart or retry is still pending. Stop early on an unexpected target, duplicate debit or missing monitor. Correlate durable commit, observed reply loss, restart, second same-key request and the completed duplicate-handling decision for that operation. Arrival alone cannot establish handler coverage. If the request was canceled before handling, record that path as unexercised. If observation is incomplete, mark coverage unresolved. Reconcile by operation in the independent ledger. Remove the fault, restore the original fixture configuration and verify ten fresh operations plus any outstanding effects. A clean rerun alone cannot erase a duplicate. If reply loss was observed but the retry never arrived, record confirmed fault exposure and unexercised retry safety. Investigate retry delivery and any separate progress promise. If the reply arrived normally, the intended loss was never exercised. If observation failed, leave exposure unresolved.

[Principles of Chaos Engineering](https://principlesofchaos.org/) informs steady-state measurement and impact limits. Use [QA methodology](../../qa-methodology/SKILL.md) to generate histories and reduce failures.
