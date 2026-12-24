# What the pilot changed

**Keep the illustrated lesson separate from live critique.** The original combined treatment failed the proposed adoption rule. It led the test model to import sample details into unrelated screens. The revised skill provides the examples for teaching and asks for an isolated target during actual review. There is no claim of a measured UX gain.

## Initial comparison

All 36 scheduled requests returned outputs. The [protocol](protocol.md) defines the six cases, controls and keys. [Reproduction instructions](README.md) describe the probe and candidate versions. B and C refer to the original candidates, not the final live route.

| Condition | Answers | Length stops | Cue met | Consequence met | Recommendation met | Reversal met | Test met |
|---|---:|---:|---:|---:|---:|---:|---:|
| A · Baseline | 12 | 2 | 7 | 5 | 6 | 1 | 3 |
| B · Procedure | 12 | 8 | 7 | 3 | 1 | 0 | 1 |
| C · Procedure and all examples | 12 | 8 | 3 | 2 | 3 | 0 | 0 |

These are individual dimensions from a model reviewer, not validated scores. A proposal could get a useful recommendation and still make an unsafe claim elsewhere. Truncated and repetitive answers remain in the denominator. The larger prompts and response limits confound comparisons. The two repeat cases yielded identical answers within each arm.

| Case | A | B | C |
|---|---|---|---|
| Invitation | Preferred the invitation once, then contradicted itself. | Retained misleading success. | Asserted access in both orders. |
| Dispatch | Lost the correct choice when swapped. | Copied the subtotal example twice. | Answered about progress instead of arrivals. |
| Export | Found recovery, with some unsupported state details. | Recognized the action but repeated itself. | Imported stage counts from the gallery. |
| Essay | Critiqued copy. | Confused prominence or failed to choose. | Favored different weights by order. |
| Confirmed return | Preserved the receipt. | Asserted a hierarchy problem. | Invented an import and missed the visible link. |
| German action | Suggested an invalid enablement condition. | Missed clipping. | Missed clipping. |

**Review limits.** Both reads are model-produced (`reviewer_kind: model_teacher`). The authoring assistant reviewed the shuffled outputs with arm labels removed, using the rendered targets and [primary annotations](primary.txt). The author knew the study design and examples could reveal the arm. A separate local text model received each answer with reference facts, without arm labels or the first review. See [secondary ratings](ratings.txt). Each line starts with the shuffled ID. M means met, X contradicted, U unshown in the five table dimensions. The two reads differed on 112 of 180 cells. For example the second screen credited cue recognition even for the subtotal copied into the dispatch comparison (IDs 34 and 35). Direct inspection of the source fixture rules that out. Retain the disagreement and treat the counts as diagnostic only. No independent human review, preference trial, actual product redesign or participant outcome is implied.

**Routing.** With four unnamed descriptions, the local model selected UX on zero of six positive prompts across two orders. With revised metadata and names it selected UX once out of six. It asked for clarification on the ambiguous prompt and selected accessibility for the WCAG request in both orders. CSS and identity routing remained unreliable. This small constrained classifier also struggled on adjacent skills. The explicit trigger index and manual routing examples remain important. Natural client discovery is unverified.

## Revised live path

The revised skill tree `cf21c077b7889726d92db696f01b09da5cec36e9` removes the sample answer from the procedure and separates the gallery from target inspection. In [12 fresh outputs](revision.jsonl) neither arm inserted the unrelated subtotal or import. Both recognized the offline recovery action. D identified the conflict between pending collection and Delivered. Both missed the clipped museum action and produced unsupported complaints about visible controls. Nine answers hit the limit. This second check changed the task, so it cannot show that isolation caused a gain. The narrow failure was absent on these inputs. Reliable visual judgment remains open.

**Decision.** Retain the methodology and optional illustrated lesson as educational resources. Reject the simultaneous example bundle for live critique. Require inspection of visible claims against the actual screen. Keep ambiguous and clipped states in regression coverage. Do not claim better model performance or release qualification. The next evaluation owner should use new cases, a stronger visual reader and independent human reviewers before drawing broader conclusions.

## Verification record

The original 36 and follow-up 12 request hashes matched offline reconstruction from the respective inputs. The initial probe succeeded. Both compact and wide panels were rendered for review. Reverting the two skill commits together in an isolated checkout restored the exact baseline tree and passed repository validation. For rollback after a squash merge, revert the squash commit through normal review and retain the pilot evidence from the original revision.
