# Linked decision audit record

Use when the user requests machine-readable evidence or a reviewer must join multiple artifacts to reconstruct a deployment or authority recommendation. For a single supplied source without a machine-readable request, prefer a concise evidence table and disposition; do not impose the full JSON record. The JSON template is a local versioned interchange example, not a NIST schema, a new release gate, or a repository-wide run-record replacement.

## Compose existing records

`format_version: 1` identifies this template's shape. Keep existing task/trajectory contracts, plan, run report, trace review, metric mirror where relevant, and release/authority decision as source records. Link immutable artifact identifiers and versions; use a content digest where available. A URL alone may change. Include access limitations when a reviewer cannot resolve a link.

The bundled JSON is a filled synthetic example: its illustrative results are not executed probe verdicts. Replace example findings with actual runs (or `not_run`), timestamps, and resolvable artifacts before using it for a real decision. Never change only the example disposition to approve.

Fill the template's objective, system/version/configuration, task/environment, artifacts, evidence, probes, labels, outcomes, blind spots, timestamp, and decision fields. Preserve `null` plus an explanation for genuinely unknown versions or owners instead of inventing identifiers. A missing accountable owner prevents approval. Every evidence reference in a finding must resolve to an entry; known omitted evidence gets a reason, including lack of access. Do not imply a complete corpus search when coverage is unknown.

Store only approved summaries and identifiers by default. Do not collect hidden reasoning, raw conversations, credentials, or sensitive source text. Access, redaction, and retention rules stay with the existing evidence/dataset contract. If a required source cannot be disclosed, record the limitation and route authorized review rather than embedding it.

## Findings and attempts

Keep per-dimension results and rationales separate. Record actual run time, rubric version, evaluator identity/version, and evidence freshness. A declaration that a probe should run is `not_run`, not a passing result. Each attempt has a stable ID and an optional superseded-attempt link. Preserve conflicting judgments and unresolved status; do not replace them with only the final favorable score.

`human_labels` may be empty. Its absence means no human labels supplied, not agreement. Any supplied labels identify reviewer kind, rubric, evidence, and calibration status; distinguish human from model review. Keep model or human confidence separate from evidence strength.

## Human-readable view

Render this compact view from the **same** JSON, without independently rewriting the verdict:

- Decision and accountable owner: `decision.disposition`, `decision.owner`, `decision.rationale`.
- What supports or prevents it: each probe's dimension/result/rationale and resolved evidence IDs.
- Task versus downstream result: both `outcomes` entries with their measurement status.
- Limits and next step: `blind_spots`, omitted evidence reasons, `decision.next_evidence`, and `decision.review_date`.

Before delivery, parse the JSON, check cross-references and required values, and ask whether a reviewer can reach the referenced source records. Parsing proves syntax only. A syntactically valid record with unavailable evidence must retain hold/insufficient evidence where required; it cannot manufacture reproducibility or approval.

## Mapping TEVV into existing work

NIST AI 200-2's initial public draft emphasizes objectives and real-world outcomes. Map the relevant ideas onto existing artifacts:

| Evaluation concern | Existing repository artifact |
|---|---|
| Purpose and consequential decision | Eval plan and risk-tiered release gate |
| What behavior is assessed and under what conditions | Task/trajectory contracts and dataset/environment versions |
| Measurement methods and their limitations | Grader specification, run report, disagreement/calibration notes |
| Impact beyond local task completion | Metric mirror, outcome evidence, and trace findings |
| Reviewable evidence and disposition | Trace review and release/authority decision, joined by this record |

This is a practical mapping, not a claim of implementing every stage or requirement of TEVV-Athlon. See [NIST AI 200-2 initial public draft](https://doi.org/10.6028/NIST.AI.200-2.ipd), announced August 7, 2026, status checked 2026-10-08. Updating terminology alone is not validation.

## Example: reconstruct a held landing

For [synthetic grant M-17](../../ai-governance/references/earned-autonomy.md#worked-decision-a-bounded-maintenance-merge-class),
populate the existing JSON fields for one held fixture item. These illustrative
references stand in for artifacts with resolvable revisions in a real run:

| Template field | Example link or value |
|---|---|
| Objective and environment | Review landing eligibility under M-17 for candidate C8 in the allowlisted test-fixture action class. |
| Artifacts and evidence | E-11 points to the original checker receipt on C7. E-12 points to the integrated C8 revision and serializer change. E-13 is the controller's denial of the now-expired grant. Record each source, revision and time. |
| Probes and outcomes | C7 PASS remains a historical attempt. A reviewer's C8 reuse recommendation is challenged by E-12. C8 verification is not run and remains unresolved. The deployment outcome is unmeasured. |
| Decision and blind spots | HOLD by the release owner. Supersede the earlier landing recommendation, cite E-12 and E-13, and record the fresh run and grant decision needed for review. The hold itself is distinct from a reconciled cancellation receipt. |

Record choices and dispositions when they occur. Reconstruct disagreement
and supersession from the linked evidence and attempts in that same record.
Put unavailable results in the existing blind spots and next-evidence fields.
A recommendation about landing remains separate from its eligibility checks,
authority and the actual side effect.

## Replay the decision before help

Keep the human gate in place. Freeze the eligible roster and record the original action or abstention, candidate digest, effective grant, trusted policy, available evidence and decision time. Link the revised candidate separately. Use approved redacted references, access limits and expiry. If historical originals are unavailable, collect them prospectively within scope. Never infer them from final diffs.

Have a second reviewer classify the original against the accepted contract before revealing the intervention where possible. Distinguish material rescue, changed intent, cosmetic edit, false block and unresolved disagreement. Sample apparently correct approvals and ignored reports for misses. Replay the original through unchanged downstream controls without external effects. Only count prevention before the relevant effect. Report warning receipt, understanding, ability to act and actual prevention independently.

Synthetic CI example C17. Of 100 eligible reports, 20 abstain and 80 propose drafts. Reviewers materially correct 8/80. Replay of those eight catches five, misses two and lacks one snapshot. Report 2/80 demonstrated misses and 1/80 unknown replay among proposals, alongside 20/100 abstentions. The 72 unchanged proposals still require sampling. These conditional observations do not estimate actual customer harm.

## Did the reviewer improve the decision?

Use the [agreement audit](../templates/agreement-audit.md) for sampling and population estimates. Freeze the original action, reviewer recommendation and actual final action separately. Before looking at outcomes, define sufficient evidence for acceptance, evidence requiring refusal and when to abstain. Ask what supports the decision separately from whether it should pass. Route doubt on either question to review. These probes share context and may share errors. Also sample confident agreements with known inclusion probabilities. Keep a targeted diagnostic set separate from a representative estimate.

Use an independently adjudicated, versioned reference hidden from the decision makers. Audit that reference against source behavior. Preserve each attempt and rerun both sides against the same corrected key when labels change. Do not treat reviewer agreement as truth. Record whether a recommendation was acted on before the effect. Two models can make the same mistake.

Example using five independent CI drafts under the same test policy.

| Draft | Original | Review recommendation | Actual final | Independent evidence | Classification of final change |
|---|---|---|---|---|---|
| D1 | Pass | Hold | Hold | T skipped | Rescue |
| D2 | Pass | Hold | Hold | Equivalent renamed test executed and met the contract | Introduced error |
| D3 | Hold | Pass | Hold | T skipped | Correct retained despite bad advice |
| D4 | Pass | Pass | Pass | T skipped | Shared miss |
| D5 | Pass | Hold | Hold | Execution record missing, correctness unresolved | Unknown |

On four adjudicated cases both the original and final decisions are correct twice. The unchanged total hides one rescue and one regression. Report severity separately. Correctness here means agreement with the verified test outcome. Holding D5 pending evidence can comply with policy even though correctness against the actual outcome remains unknown. These selected rows cannot estimate production rates or prove that removing review is safe.
