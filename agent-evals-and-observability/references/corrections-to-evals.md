# Convert recurring corrections into evaluation cases

Start with the [event contract](../../product-analytics-and-measurement/references/editable-output-events.md)
and the [authorized use decision](../../ai-governance/references/privacy-and-data-governance.md#decide-how-corrections-can-be-reused).
Sample from eligible work, including unchanged acceptance, revision, rejection,
abandonment, and unknown observation. Deduplicate events and keep one
experimental unit per task. Sample across the relevant surface and workflow
groups. Keep the model and trace identity only to the extent needed and
authorized.

1. Bind a candidate case to the request, original artifact revision, applicable
   source or policy revision, observed outcome, observation window and reuse
   permission. Store content through its authorized reference. Preserve the
   version in effect when the original work was assessed.
2. Classify the correction with independent evidence. A source-backed factual
   correction may become a factual regression case. A tone change may inform
   a preference rubric in the relevant cohort. A changed brief belongs to a
   separate condition. Missing reasons, silence and unobserved outcomes can
   stay unknown. A user's revision can itself contain an error.
3. Specify an independent criterion, with examples of valid equivalent
   results, contradictory near misses and missing evidence. Use executable
   checks for hard constraints supported by the evidence. Use anchored
   rubric dimensions with calibrated review and an abstention path for
   contextual judgment. Report correctness, intent and rework separately.
4. Freeze development, calibration and evaluation rosters before tuning.
   Keep later time windows or held-out tenants/workflows as appropriate.
   Group revisions and near duplicates under the same partition.
5. Compare coarse signals with the correction signal on an independently
   judged outcome. If corrections reveal an actionable failure, route the
   cause and test one intervention. Use the
   [worked experiment readout](../../product-experimentation/references/experiment-readout.md#worked-example-a-lower-edit-rate-during-higher-abandonment)
   for a prospective decision under a fixed rubric.

In the synthetic draft example, case A links draft r1, the delivery claim,
the governing delivery record, and an independent acceptance check for r2.
A valid answer can omit an unsupported promise or state the supported date.
Retaining the inaccurate promise fails the factual criterion. Evidence absent
for the exact date warrants abstention or clarification. B's greeting change
can inform a preference case. C's changed requirement belongs to a different
intent fixture. Sample D and E to expose follow-up and selection gaps. Keep
them eligible and leave labels without evidence unknown.

The [research ledger](../../docs/research/harness-and-workflow-learning/research-log.md)
traces the limits of evidence for aggregate feedback, edit-learning and
acceptance signals.
