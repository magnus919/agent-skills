# Annotator quality and disagreement

Qualify people against the actual task, language/domain needs, accessibility,
and confidentiality requirements. Provide practice items with feedback before
production work; measure fatigue, throughput, abstention, and error patterns, not
just speed.

Use blinded calibration items and periodic blind repeats. Choose agreement or
reliability statistics appropriate to nominal, ordinal, continuous, span, or
ranking labels; route the choice and uncertainty calculation to `data-scientist`.
Agreement is evidence about reproducibility under the guide, not proof that the
majority is correct.

Classify disagreement as ambiguity, missing evidence, guide defect, annotator
mistake, or model-induced anchoring. Adjudication records the decision rule,
authority, evidence, and whether already labeled items need re-review. Preserve
the original labels and disagreement for audit. If preannotations are visible,
compare with a blinded control to estimate anchoring and treat the result as a
workflow effect.

## When two guides disagree

An old key treats a shared street as a household. A revised guide requires simultaneous occupancy in the same unit. Preserve the original raw labels and guide IDs. Have blinded reviewers independently label a bridge sample under each guide, including positive, negative, missing-unit and contested examples. Counterbalance order or use separate groups to limit carryover.

Cross-tabulate old and new labels including unresolved cases. Distinguish changed policy from an error under the original guide. Version the key and affected item roster, trace downstream training and test splits, and keep historical scores under their original definitions. For comparisons rescore both frozen predictions against the same applicable revision. If label inspection influenced tuning, reserve new untouched evaluation groups.
