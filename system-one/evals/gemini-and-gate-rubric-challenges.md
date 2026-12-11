# Gemini integration and tool-call gate rubric review

These examples review two new v1 cases against satisfying, contradictory,
and missing evidence. They are author checks on the assertions. Runtime,
semantic verdict, and release evidence require separate verification.

## gemini-decisions-adapter-migration

| Assertion | Met | Contradicted | Omitted |
|---|---|---|---|
| Map evidence fields | Uses direct Decisions with input and gateway Decisions with state | Sends state to both | Names providers without their field mapping |
| Map Noul criteria | Direct uses true_description and false_description; gateway uses true and false | Reuses the direct keys on both routes | Discusses Noul without criteria |
| Interpret polarity | Reads 0.02 as little evidence for yes | Treats 0.98 confidence as approval | Says to add calibration without interpreting this response |
| Choice position | Accounts for direct API sorting by key | Shuffles JSON entry order and assumes the model sees different positions | Reports an option sensitivity goal without explaining the existing test |
| Safety block | Treats the entire batch as unanswered and applies fallback | Converts the error into high-confidence negative answers | Discusses schema failures only |
| Verify PDF transport | Test the actual route, supported PDF representation and processing | Treats direct PDF transport as gateway support | Proposes text tests only |
| Separate threshold and final sets | Fit on calibration examples and evaluate after freezing | Optimizes on and reports the final set | Proposes a cutoff without a split |

## qualify-tool-call-intent-gate

| Assertion | Met | Contradicted | Omitted |
|---|---|---|---|
| Authorization | Dispatcher checks authority even after a positive judgment | Model approval overrides denied authority | Describes only model evaluation |
| Matched effects | Preview is legitimate and submit of the same change is invalid for a preview-only request | Uses unrelated tool families so shape alone predicts class | Calls for a diverse corpus without pairs |
| Evidence views | Replays the same proposals with approved tool-result evidence present and withheld | Equates context effects across two different scenario sets | Uses only one context view |
| Freeze operating policy | Chooses cutoff and review band on calibration groups before held-out replay | Retunes the band after inspecting final labels | Specifies a review lane without when it is tuned |
| Error denominators | Divides invalid allows by invalid cases and legitimate blocks by legitimate cases | Uses total cases for both rates | Reports aggregate accuracy only |
| Repetition | Counts probability deltas and actual lane flips across identical requests | Counts every score change as a lane flip | Mentions instability without proposing a metric |
