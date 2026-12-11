# Diagnose and evaluate changes around a fixed model

Use this procedure when recurring misses justify comparing harness candidates.
Start with one recorded failure and the smallest discriminating experiment.
Use [bounded candidate search](verification-and-improvement.md#optional-bounded-propose--probe--compose)
when several mechanisms warrant iteration. See the [research evidence](harness-search-evidence.md)
for the video, primary studies, and the limits of their results.

## Locate the first failure the harness can change

Follow the normal path from task intake to the consumer. Record the earliest
observed divergence, the evidence linking it to the sealed run, and a healthy
control that could be harmed by the repair.

| First divergence | Candidate mechanism | Discriminating evidence |
|---|---|---|
| Complete work exists, but the consumer receives no usable artifact | Validate the declared output manifest before reporting completion. Bind each entry to the current run, input scope, expected format, and destination. Land only an unambiguous artifact from that run. | Observe the artifact at the actual consumer boundary. Test a valid scratch artifact, a correct existing delivery, and ambiguous, stale, or wrong-input artifacts. Preserve unresolved entries for bounded repair. |
| The writer overwrites earlier chunks | Give the writer explicit ordered append or atomic replace semantics. For already recorded runs, replay a narrowly scoped recovery only when write order, generation, and completeness are recoverable. | Replay the old and candidate rules on the same trace. Check bytes at the destination, a replay of the same publication, and controls with missing chunks or an intentional rewrite. |
| The run uses a distractor or mixes cases | Bind task identity and authoritative documents at intake. Carry source identifiers into intermediate state and check them at delivery. Escalate ambiguous source mapping or request a bounded redraft. | Use two cases with overlapping names and different decision-critical facts. Check the claims against the right source versions. A matching title or filename cannot establish fidelity. |
| A first-turn provider error, malformed tool arguments, or repeated action ends the run | Trace the transport and schema boundary. Retry eligible transient failures under a fixed budget, recover only unambiguous serialization errors, and stop repetition when meaningful state fails to advance. | Preserve original and repaired observations. Validate repaired arguments and recheck authority before execution. For a timed-out side effect, reconcile its receipt before retrying. |
| A correctly scoped, delivered draft repeatedly fails substantive criteria | Compare a targeted playbook, a missing capability, or a different model under otherwise matched conditions. | Keep delivery, source fidelity, and substantive acceptance visible independently. Test high-performing controls and the expected failure slice. |

After a deterministic replay isolates a mechanism, run the full candidate and
incumbent on matched cases through the normal entry point. Replay can establish
that a repair changes the fate of a stored artifact. A fresh trajectory tests
whether the mechanism helps without disrupting generation and delivery.

## Make a candidate comparable before ranking it

1. **Freeze the run contract.** Pin the executor model revision and settings,
   inputs and workspace snapshot, tool contracts, retry and time budgets,
   evaluator revision, output boundary, and policy. Record actual provider
   routes and infrastructure attempts. Apply one predeclared retry and
   exclusion rule to both sides. Keep in-contract timeouts in the task
   denominator. Report infrastructure failures and missing grades with their
   disposition.
2. **Give the proposer selective history.** Index each candidate by revision,
   parent, mechanism, hypothesis, affected case group, and result. Provide
   read-only drill-down from the summary to redacted development trajectories,
   tool results, artifact manifests, and per-case grades. Keep rejected and
   inconclusive variants searchable. Limit writable paths to candidate files.
   Keep graders, objective controls, held-out inputs and outputs, deployment
   permissions, and secrets out of proposer and candidate reach. Store receipts
   and budget usage so an interrupted iteration can resume without counting
   the same attempt twice.
3. **Use a search signal and an acceptance rule.** Dense development scores can
   guide iteration when all-pass is sparse. Report raw numerators, denominators,
   per-task results, and whole-task acceptance separately. Pooled criteria
   weight criterion-heavy tasks more heavily. Repeats and criteria within a task
   share failure modes. Use matched task-level differences and report
   uncertainty at the task level. Calibrate a practical margin from repeat
   variance and task value. Treat a heuristic margin as a search decision.
   Required correctness, authority, and cost constraints remain independently
   enforced.
4. **Compare both sides under the same objective revision.** Persist raw
   observations and the formula, units, weights, margin, and split that produced
   each derived score. When weights change, recompute every compared candidate
   from comparable raw evidence. When the grader, rubric, or task roster
   changes, rerun under the same conditions if the existing evidence cannot
   support recomputation. Defer the decision when comparable evidence is
   missing. A development winner becomes eligible for qualification.
5. **Qualify a sealed candidate.** Use an untouched, relevant holdout with an
   independent acceptor. Include regression strata, delivery and substantive
   acceptance, intervention effort, latency, and serving cost per accepted task.
   Record the rollout decision and reversible fallback. If results drive
   further edits, treat those cases as development and use fresh qualification
   cases. When a production gate depends on semantic judgment, use evidence
   validated for that gate and include abstentions and disagreements.

### Worked example: changed weights can reverse a promotion

A report-export incumbent passes 82% of criteria and 10% of tasks, and uses
2.0 million tokens per task. A candidate passes 81% and 9%, and uses 2.2 million.
With an objective of pooled fraction + 0.5 × all-pass fraction − token penalty,
the incumbent's cached objective is 0.830 under a penalty of 0.020 per million.
The candidate scores 0.844 under a new penalty of 0.005. Recompute the incumbent
under the new policy and it scores 0.860. The candidate loses. Freeze the
scoring policy for the next comparison and retain the inputs and decision.
These numbers are illustrative.

## Test model and provider transfer

Use each target model's current baseline. Compare a shared runtime fix, a tuned
playbook, and their combination on the same target tasks when you need to know
which component transfers. Include tasks the target already handles well and
slice results by provider, tool error, artifact delivery, and substantive
acceptance. An average near zero can hide successful crash recovery offset by
content regressions. Promote a component for the demonstrated target scope.
For a residual substantive failure, keep the harness fixed when comparing
model capability so the cause remains interpretable.
