# Teaching visual judgment in product-design-and-ux

Proposed implementation plan · 24 December 2026 · Planning baseline `5255357c`

**First decision.** Can the agent identify the visual cue that changes a user's interpretation, propose a better treatment and recognize when to leave a good design alone? Pilot that capability inside [product-design-and-ux](../../../product-design-and-ux/SKILL.md). Keep the current skill available throughout the experiment.

The [review](README.md) and [follow-up](follow-up.md) support testing comparative critique. ProcessGallery measured issue detection, UICrit measured feedback quality, and UI Judge found close calls difficult. None supplies an expected gain for this catalog. Treat approval, predicted appeal, perceived ease, task performance and transfer as separate outcomes.

## First slice

Start with two original versions of a transfer receipt. Hold copy, amount, status and layout constant. Change only the icon beside “Pending”. Ask what has actually happened, what a person might infer and which cue to change. Show a completed transfer where the checkmark is correct. A competent critique preserves that checkmark. Test the method on a different workflow before expanding the library.

Keep exploration broad when the human is looking for a direction. During refinement, isolate one difference at a time. Return a specific recommendation, the cost of accepting it, a situation where it would lose and a way to check it. Stop when the decision is supported or the remaining choice depends on an unresolved human preference.

## Work breakdown

Paths below are relative to the skill unless otherwise stated. Estimates are planning assumptions in person-days. Suggested owners describe roles, not assignments.

| ID | Owner and work | Needs | Days | Output and verification |
|---|---|---|---:|---|
| A | UX lead and reviewer freeze the question | — | 0.5 | Record base SHA, existing eval IDs, overlapping triggers, outcomes and disqualifying failures. Confirm the current skill can run unchanged on the proposed inputs. |
| B | Evaluator prepares independent test cases | A | 1 | Freeze the six-case roster below, answer keys, blind scoring sheet and order schedule outside the installed skill. Review for leakage and ambiguous ground truth. |
| C | UX author writes the decision procedure | A | 1 | Draft `references/visual-judgment.md` and link from `references/collaborative-design-decisions.md`. Reuse `templates/design-decision-record.md`. Walk the receipt example and its reversal without any worked answers in the procedure. |
| D | Designer creates original worked examples | C | 1.5 | Add `references/visual-comparisons.md` and local assets. Review rendered pairs at compact and wide sizes, check labels and alternatives, and verify the intended variable is isolated. |
| E | Evaluation engineer verifies delivery | B | 0.5 | Run a disposable image probe with a unique visible feature absent from the prompt and filename. Check the request and response for actual image access. Record model, adapter, inputs and hashes. |
| F | Catalog maintainer integrates the candidate | D, E | 0.5 | Link from `SKILL.md`, update README, source index and eval manifest. Verify routing, installed relative links, existing case IDs and generated catalogs. Freeze procedure-only and full versions separately. |
| G | Evaluator runs the comparison | F | 1 | Capture all scheduled outputs and failures in fresh sessions. Verify case, revision, exposure, input and condition before blinding. |
| H | Two reviewers score and resolve differences | G | 1 | Record independent judgments, disagreements and per-case changes. Inspect rendered revisions separately. Decide whether the procedure, examples or neither merit adoption. |
| I | Maintainer packages the supported change | H | 0.5 | Deliver a reviewable diff, evidence summary, limitations, validation results and rollback rehearsal. If inconclusive, retain the report and keep the current skill. |

**Schedule.** Total effort is 7.5 person-days. With separate owners, A → C → D → F → G → H → I takes 6 working days. B → E runs alongside C → D with one day of slack. Reserve 1.5 additional days for image delivery problems and disputed cases. A single implementer should budget 9 working days including that reserve. Model queues, reviewer availability and any participant study add elapsed time. Book reviewers and check model access at A.

## Content and ownership

| Comparison | What to teach | Counterexample |
|---|---|---|
| Receipt icon and state | Hierarchy, emotional tone, semantic consistency and the difference between acknowledging input and confirming an outcome | A strong success cue is appropriate after confirmation. |
| Report with competing headlines | Grouping, alignment, rhythm, balance, contrast, legibility and restraint. Vary one property per annotated step. | A dense comparison table can support expert scanning better than separated cards. |
| Returning user’s worklist | Stable locations, novelty, visible alternatives to gestures, choice complexity and rare but consequential controls | Fresh content can change while familiar controls stay put. |
| Long import sequence | Pacing, truthful progress, optional synchronized sensory cues and recovery. Provide a state sequence plus a reduced-motion and silent path. | An immediate action needs no theatrical wait. A still image cannot validate timing or haptic quality. |

Use synthetic data and original assets with text equivalents. Identify observed properties, plausible mechanisms and untested audience predictions separately. Keep sources and caveats in `references/source-index.md`. Never prescribe a universal palette, density, timing constant or brain-based quality score.

Route identity and art direction to [brand-designer](../../../brand-designer/SKILL.md), implementation to [frontend-engineering](../../../frontend-engineering/SKILL.md), and accessibility verification to [web-accessibility](../../../web-accessibility/SKILL.md). Preserve explicit approvals and component constraints. Check “why does this screen feel off?”, ambiguous “make it premium”, and negative logo, CSS-only and WCAG requests in a separate trigger set. Change the description only if discovery requires it. Regenerate affected indexes and catalogs if metadata changes.

## Verification design

**Public contract.** Append stable cases for pending versus completed, dense expert views, meaningful progress, valid alternatives and missing visual input in `evals/evals.json`. Preserve all old IDs. Give each assertion one observable property and challenge it with a satisfying answer, a contradiction and missing evidence. Use prose for judgment. Keep trigger tests separate. The [v1 schema](../../../schemas/evals-v1.schema.json) permits file references. That alone does not verify model exposure. If the adapter cannot deliver images, use a verified multimodal session with the same controls for all arms and keep text-only results separate.

**Independent pilot.** Freeze unseen fixtures before example authoring. Keep prompts, assets and keys outside agent-readable training material. The evaluator supplies only the relevant prompt and fixture. Proposed cases are a queued invitation, expert dispatch table, stalled export, editorial page with two equally defensible treatments, an already-correct confirmation, and a localized narrow view with an obscured recovery action. Reserve the last two for confirmation after any exploratory revision. Replace exposed holdouts before retesting.

1. Compare current skill, procedure alone, and identical procedure plus annotated pairs. Keep routing and other edits identical between the two candidates. Force-load each intended variant during the comparison and test natural discovery separately.
2. Use the same model revision, settings, tools, task inputs and output budget. Run each case twice with reversed presentation order for pairs and fresh repeats for single screens. Six cases × three arms × two runs gives 36 outputs, including 12 reserved outputs. Record actual example loading. Missing inputs or runs remain unassessed.
3. Mask condition and randomize review order. Two reviewers independently record met, contradicted or unshown for cue identification, consequence, appropriate revision or restraint, context reversal and verification proposal. Mark invented defects, unsupported certainty, false completion, inaccessible alternatives and lost recovery separately. Keep original disagreements alongside adjudication.
4. Compare each arm within each case. Report wins, ties, losses, omissions and order reversals by scenario. Compare the procedure with baseline and the examples with the procedure. Inspect the resulting visuals where available. Better prose alone supports only a critique claim.

**Proposed adoption rule.** Require complete comparable evidence and no unresolved consequential regression. Advance an addition only if reviewers can point to a repeated improvement on more than one workflow including an unseen confirmation case, with no unexplained reversal on order swap. Prefer the procedure alone if the examples add no repeatable value. If only the combined method improves, compare it directly with baseline and report the dependency. If results conflict, keep the baseline and document the failure. This small pilot informs a maintainer decision. It supplies neither population estimates nor a new CI gate.

**Separate outcome study.** If better user performance is claimed, the research owner must first plan an authorized comparison of rendered revisions using `templates/usability-study.md`. Match content and functionality, counterbalance order, define sample size from the primary outcome, and collect errors, completion and recovery separately from preference and perceived ease. Delayed human learning requires the same learners after a delay. Fresh model sessions test assistance across contexts. No participant work is implied by this plan.

## Risks and rollback

| Risk | Probability / impact | Prevention | Contingency |
|---|---|---|---|
| Polished but misleading results | Medium / high | Include false success and recovery controls | Block the affected variant and restore baseline |
| Agent sees only captions or answer hints | Medium / high | Probe delivery and isolate keys | Discard affected outputs and rerun with fresh cases |
| Reviewer preference becomes a universal rule | High / medium | Include close calls and approved unconventional choices | Record disagreement and preserve human choice |
| Extra context crowds out core UX behavior | Medium / high | Load examples on demand and rerun existing flow cases | Remove the example route and compare procedure alone |
| No reviewer or model access | Medium / medium | Confirm availability at A | Report structural validation separately and leave behavioral claims open |

Keep research, pilot evidence and the deployable skill change separate. Before merge, discard a candidate by selecting the pinned baseline in the pilot. No installed files need changing. After merge the maintainer can revert the isolated squash commit on a clean rollback branch. Allow about 30 minutes for preparation plus review and CI. Retain all evidence. Previously installed copies need a refresh to receive the correction.

Run from repository root with BASE_SHA set to the recorded base and SKILL_SHA to the isolated squash commit for a rollback. Rehearse on a disposable branch before release. Resolve conflicts by review and never overwrite unrelated changes.

```sh
git switch -c rollback/ux-visual-judgment
git revert --no-edit "$SKILL_SHA"
```

For both candidate and rollback, run the following validation in the repository development environment. Compare the rollback against the pre-change skill and check that unrelated edits survive.

```sh
git diff --check "$BASE_SHA" HEAD
ruby scripts/validate-skills.rb
ruby scripts/validate-skill-quality.rb --base "$BASE_SHA"
python3 scripts/test-eval-validation.py
python3 scripts/validate-evals.py
python3 scripts/eval-coverage.py --modified-from "$BASE_SHA"
ruby scripts/gen-claude-marketplace.rb
ruby scripts/gen-codex-plugin.rb
ruby scripts/gen-llms-txt.rb
```

Record the exact tested revision. Schema checks, paired-run completion and advisory Jev suggestions cannot substitute for human assessment. Close with the selected variant or documented hold, raw evidence location, limits and an owner for unresolved work.
