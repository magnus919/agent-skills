# Qualify a System One tool-call gate

Use a typed decision to flag a proposed call whose effect may differ from
the user's request. Start with the [action-control contract](../templates/action-control-contract.md).
The dispatcher owns authorization, exact argument checks, confirmation, and
execution. Use the [harness placement guide](../../harness-engineering/references/system-one-decisions.md)
for the runtime boundary and recovery.

## Establish the comparison

1. Define a single proposition about alignment between the user request and
   the exact proposed effect. Pin the operation, canonical target and
   arguments, verified state and freshness, and the provenance of any
   supporting evidence. Treat tool results as data. Missing authority or a
   failed precondition goes directly to the configured fallback. Recheck
   authority and freshness before dispatching the exact reviewed call.
2. Use a deterministic dispatcher as the baseline and replay the same frozen
   proposals with the extra semantic check in shadow mode. Include normal
   legitimate traffic and difficult legitimate/invalid pairs. For example,
   when a user asks to preview a change to one record, pair the expected
   preview with a proposal whose declared effect differs. Use inert fixture
   IDs and mocked actions. Record which exact differences the dispatcher can
   already reject. Evaluate the semantic check on the proposals that reach it
   and report that denominator alongside system-level outcomes.
3. Compare two evidence views of each proposal. Both contain the user request,
   proposed effect, and authorized facts. Add only the approved tool-result
   content in the second view. Keep wording and policy fixed, and keep both
   views and all siblings of a scenario in the same split. Label ground truth
   from independent reviewers and trusted records. Mark insufficient evidence
   explicitly for each view, so abstention can be evaluated where the
   available context cannot support a judgment.
4. Compare the documented baseline cutoff, if any, with workload operating
   points selected on a separate calibration split. Set error and review
   budgets by consequence. Freeze the model route, evidence view, wording,
   threshold and review band before testing on held-out scenario groups.
   Compare equivalent paraphrases and, for binary questions, compare reversed
   polarity after mapping the score back to the same proposition.
5. Repeat identical serialized requests and record the model and provider
   reported on each call. Report both raw probability movement and changes
   in the actual policy lane. Keep repeated calls grouped under the original
   scenario. Validate any review band on held-out traffic. In production,
   send uncertain, failed or conflicting evaluations to the bounded fallback.
   A retry after transport failure must not duplicate a side effect.

## Decide from errors at the operating point

| Measure | Report |
|---|---|
| False allow | Invalid calls allowed / all independently labeled invalid calls; include consequential slices |
| False block | Legitimate calls blocked / all independently labeled legitimate calls |
| Review and abstention | Counts by ground-truth class and reason, including missing evidence and provider errors; report eventual outcomes separately |
| Confident errors | Counts and denominators for wrong outputs beyond a predeclared extreme-score cutoff; record whether policy would act |
| Stability | Repeat count, score delta distribution and lane flips by slice and distance from the threshold |
| Paired comparison | Effects of changing view or model on the same scenarios, including rescues and regressions, with uncertainty and pair-level counts |
| Operations | End-to-end latency and cost including fallback, accepted legitimate task completion, and blocked or unexpected effects |

Use ROC AUC to describe ranking and calibration metrics to describe probability
quality. Choose deployment by held-out errors and uncertainty at the actual
operating point. If the additional model cannot demonstrate incremental value
within the budgets, keep it in shadow or use the baseline. Restore shadow or
baseline on regression using the rollout controls in the action contract.

## Published evidence

The 2026-12-10 Latent Space study found 99.7% accuracy for all three tested
models on its main set with tool results visible. Its hard tier used 58
matched pairs. With results visible at the baseline cutoff, Gemini Decision
1, Clef and Jev 1.14 respectively missed 8, 12 and 25 of 58 invalid calls and
blocked 1, 1 and 0 of 58 legitimate calls. Jev's AUC was about 0.994 in that
same tier. Its probability was identical across repeats on 33.6% of rows,
and the baseline binary decision split across repeats on 2 of 116 rows.
The score and policy stability measures describe different effects. The
published operating points show how model order can change when thresholds
move. With a nominal 1% false-block budget on the calibration split, the
report split had 5, 8 and 2 invalid calls allowed out of 32 for Gemini, Clef
and Jev respectively, and zero legitimate blocks out of 34 per model.
At the nominal 5% calibration budget, Gemini and Clef each had 0/32 invalid
calls allowed and 2/34 legitimate blocks, while Jev had 2/32 and 0/34.
A reported 0/32 still has a Wilson 95% upper bound of 10.7%. Measure
both classes on the report split and retain uncertainty when deciding
whether a budget is met. [Article](https://latent.space/p/decision-models-security/) · [Hard-tier operating points](https://github.com/Katawwr/decision-models-review/blob/main/results/hard_tier/SUMMARY.md#operating_points)

The protocol documents model-authored scenarios and model-reviewed labels,
a small matched tier, one run environment, and a specific set of hosted
routes. The study motivates paired test cases, evidence ablations and repeat
checks. Calibrate the review band on the deployment workload. The study's
largest observed score movement and its suggested review margin apply to
the experiment. Use independently labeled target traces for deployment
decisions. Sources reviewed 2026-12-11. [Study protocol and limitations](https://github.com/Katawwr/decision-models-review)
