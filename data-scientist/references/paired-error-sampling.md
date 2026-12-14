# Can a disagreement sample support a quality claim?

Define the estimand first. The probability of agreement conditional on both workers being wrong differs from the probability of being wrong conditional on agreement. Neither follows from the raw agreement rate. [Kim et al.](https://proceedings.mlr.press/v267/kim25e.html) motivate measuring dependence directly.

Freeze paired decisions and obtain independent references. Cross-tabulate both correct, A only correct, B only correct and both wrong. Split both wrong into identical and different errors. Preserve abstentions and unresolved references separately. Report error overlap against the product of marginal error rates as a descriptive comparison. Common case difficulty can induce dependence without shared training.

Example — 190 agreements out of 200, all ten disagreements reviewed. Even perfect repair of those ten leaves 190 unobserved labels. Do not infer accuracy. Sample agreements by source, predicted class and severity with recorded inclusion probabilities. Weight back to production counts. For missing labels report best and worst bounds. A zero-probability stratum precludes a design-based estimate there.

For independent representative Bernoulli trials with zero errors in n observations, the one-sided 95% upper bound is 1 − 0.05^(1/n). At n = 30 it is about 9.5%. This approximation to operational risk assumes a stable population. Do not use it for thirty rows from one household. Split and resample independent clusters, respecting the sampling design and pairing. With one cluster seek additional independent groups. Keep rare targeted challenges outside rate estimates.

Predeclare the maximum tolerable escape rate. If the upper bound exceeds it, hold the claim and specify the additional sample needed. Send operational audit design to agent-evals-and-observability.
