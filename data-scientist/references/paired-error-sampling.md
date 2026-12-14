# Can a disagreement sample support a quality claim?

Define the estimand first. The probability of agreement conditional on both workers being wrong differs from the probability of being wrong conditional on agreement. Neither follows from the raw agreement rate. [Kim et al.](https://proceedings.mlr.press/v267/kim25e.html) motivate measuring dependence directly.

Freeze paired decisions and obtain independent references. Cross-tabulate both correct, A only correct, B only correct and both wrong. Split both wrong into identical and different errors. Preserve abstentions and unresolved references separately. Report error overlap against the product of marginal error rates as a descriptive comparison. Common case difficulty can induce dependence without shared training.

Example — 190 agreements out of 200, all ten disagreements reviewed. Even perfect repair of those ten leaves 190 unobserved labels. Do not infer accuracy. Sample agreements by source, predicted class and severity with recorded inclusion probabilities. Weight back to production counts. For missing labels report best and worst bounds. A zero-probability stratum precludes a design-based estimate there.

For independent representative Bernoulli trials with zero errors in n observations, the one-sided 95% upper bound is 1 − 0.05^(1/n). At n = 30 it is about 9.5%. This approximation to operational risk assumes a stable population. Do not use it for thirty rows from one household. Split and resample independent clusters, respecting the sampling design and pairing. With one cluster seek additional independent groups. Keep rare targeted challenges outside rate estimates.

Predeclare the maximum tolerable escape rate. For a strict below-target claim, if the upper bound meets or exceeds it, hold the claim and specify the additional sample needed. Send operational audit design to agent-evals-and-observability.

## Zero events in clustered samples

Never use a percentile bootstrap to bound an all-zero sample. It cannot produce any unseen failures. For a statewide claim require a complete statewide sampling frame covering eligible agreements. For a finite frame with G households and a simple random sample of g distinct households without replacement, fully adjudicate every eligible agreement in each sampled household. Under zero observed errors, retain the largest integer K for which C(G−K,g)/C(G,g) ≥ 0.05, taking impossible combinations as zero. This inverts the exact probability of missing all K affected households. It bounds affected households at one-sided 95% confidence.

For a conservative row-rate bound, assign every eligible agreement in the K largest households in the frame an error and divide their combined size by the frame’s total eligible agreements. Use known eligible counts and mutually exclusive clusters. Do not substitute the household fraction when sizes vary. For example, with 100 households with identical eligible agreement counts and 50 completely audited, zero misses leaves K = 4 possible at this level. Five affected households would have less than 5% chance of escaping the sample. With partial adjudication, informatively missing outcomes, unequal sampling or an unknown frame, hold certification until a valid design-specific bound is available.
