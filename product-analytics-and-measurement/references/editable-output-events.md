# Measure an editable output from opportunity to outcome

Version the event contract with the workflow owner. Start from a product
decision and define the eligible decision unit before instrumenting it.
Receipt times are useful for observability. Use occurrence times and an
explicit follow-up window for cohort measurement.

| Event or observation | Meaning |
| --- | --- |
| Eligible | This task meets the measurement population rule, including eligible tasks with no generated or shown artifact. |
| Shown | A specific artifact revision became available for the user to inspect on an observed surface. A server-side generation alone only establishes generation. |
| Revised | A new artifact revision exists and links to its preceding revision. A field can hold an optional authorized reason. Save counts and keystrokes are not acceptance. |
| Accepted | The declared workflow acceptance event happened, such as an independent check followed by sending the approved revision. |
| Rejected | The user or verifier recorded rejection under the workflow contract. Keep the explicit reason if authorized. |
| Abandoned | The workflow was observed through its full follow-up window with no qualifying disposition. Record the window and available evidence. |
| Outcome unknown | The surface, identity join, or follow-up was unobservable. Track the coverage gap even when the earlier exposure is known. |

Use an idempotency key per logical event. Retries keep the same key. Include
the contract version, opaque scoped task/artifact/revision IDs, role class,
surface, occurrence and receipt times, observation source, and authorization
reference only where needed. Enforce tenant isolation and prohibit unrelated
payload collection in the telemetry contract. Use a governed source pointer
for content review only when its purpose and access have been authorized.

Report shown/eligible, revised/shown, and verified accepted/eligible at the
declared deadline. Also report known terminal dispositions and unknown outcomes
by surface. Use each unit once per denominator and define whether an event or
unique task is the numerator. Compare like follow-up windows. An unknown
outcome remains unknown even if it is in the eligible denominator. When
useful, report a range bounded by the possible outcomes of missing cases.

## Worked example: synthetic support drafts

| Task | Exposure and observations | Disposition or interpretation |
| --- | --- | --- |
| A | Shown r1, revised r2 removed a false delivery claim. The revision event was delivered twice with one event key. An independent source verifies r2 and the workflow records acceptance. | One revised task and one verified acceptance. The factual correction is a candidate for evaluation. |
| B | Shown r1, an operator changes the greeting in r2. The independent check and acceptance are both recorded. | One revised task, one verified acceptance, and a preference signal. |
| C | Shown r1, a new requirement changes the user request before r2. The workflow records explicit rejection of the draft. | One revised task. The revised brief cannot be judged against the old request as a factual correction. |
| D | Shown r1 on the API surface. Subsequent artifact outcomes occur outside observed coverage. | One known exposure, unknown later revision and acceptance. |
| E | Eligible. The observed workflow window closes without exposure or a terminal action. | One abandoned task under this example's rule. |

There are five eligible tasks, four shown, three observed revised tasks and
two verified acceptances. Report 4/5 exposure, 3/4 observed revision, and 2/5
verified acceptance, with one known follow-through gap. Never compute four
edits from the duplicate. The API unit's later actions cannot be inferred from
silence. An editable draft example and data-use boundaries are given in
[the design reference](../../product-design-and-ux/references/ai-interaction-and-uncertainty.md#worked-example-editing-a-reviewable-draft)
and [the governance reference](../../ai-governance/references/privacy-and-data-governance.md#decide-how-corrections-can-be-reused).
See the [research ledger](../../docs/research/harness-and-workflow-learning/research-log.md)
for support and limits.
