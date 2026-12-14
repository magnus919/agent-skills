# Agreement audit

Freeze the eligible roster, input snapshot, definition, reference version, worker revisions, judge visibility, sampling seed, budget and maximum tolerated escape rate by consequence. Save independent first answers before revealing another answer. Log abstentions, timeouts and unmatched cases separately. Never silently drop them from the roster.

## Measure what disagreement routing misses

1. Partition completed pairs into agreement and disagreement. Stratify agreements by risk, predicted class (include confident negatives), source and rare conventions. Draw a simple random sample within each stratum with equal positive inclusion probability and record that probability. Review disagreements too. Keep deliberately adversarial probes separate from prevalence estimates.
2. Obtain prediction-blind reference judgments from authorized source records or independent domain reviewers. For agreement rows count confirmed shared errors, correct agreements and unresolved references. For disagreements record which worker was correct, whether both were wrong and whether review repaired or introduced an error.
3. Report population, audited count, errors and unresolved count by stratum. Estimate escaped errors under disagreement-only review by summing population × audited shared-error fraction over representative agreement strata. Divide by the eligible roster for the shared-error contribution per input. Also report conditional risk among agreements. Bound unresolved labels both ways. An unsampled stratum leaves its risk unknown. Include design-appropriate uncertainty and cluster related records.
4. Repeat the same frozen cases across independent runs. Track case-level answer flips and changes to routing even if aggregate accuracy is constant. Keep repeats grouped by case. On a disputed answer key preserve the original, record conflicting evidence and obtain independent adjudication. Version corrections and rescore all affected results.

Example — 900 agreements, 100 disagreements. A simple random audit of 90 agreements finds two confirmed shared errors and no unknowns. Estimate 20 escaped cases, about 2.22% of agreements or 2% of all inputs, before sampling uncertainty. This excludes errors introduced by review. If review capacity cannot establish the required bound, hold promotion.

[Kim et al., ICML 2025](https://proceedings.mlr.press/v267/kim25e.html) document correlated errors. [The talk at 16:33](https://ai.engineer/talks/Fa3hQVIKShw-just-in-time-ontologies-what-cheap-intelligence) reports an unresolved sign dispute. Unanimity alone cannot adjudicate it.
