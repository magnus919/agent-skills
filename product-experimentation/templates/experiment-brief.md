# Experiment Brief

Carry over assumption ID, journey dependency, source, fixed terms, decision owner and reopening criteria. Record the agreed decision rules and date before running. If agreement is missing, keep this a proposal.

Translate an assumption into a testable experiment. Complete the plan through Decision Criteria before running. Leave Results and Decision blank until evidence is available.

## Header

- **Experiment name:**
- **Date:**
- **Owner:**
- **Source assumption:** (link to assumption map entry)
- **Decision to be made:** (what decision does this experiment inform?)

## Hypothesis

- **Independent variable:** (what changes)
- **Dependent variable:** (what outcome is measured)
- **Predicted direction:** (increase / decrease / no change)
- **Smallest effect that matters:** (below this, the change is not worth shipping)
- **Null hypothesis:** (what we would conclude if there is no real effect)

## Method

- **Selected method:** (qualitative interview / prototype test / concierge test / fake door / feature flag / A/B test)
- **Rationale for method choice:** (why this method and not a lighter or heavier one)
- **Alternative methods considered and rejected:**

## Design

- **Target population:**
- **Sample size / number of participants:**
- **Allocation:** (if applicable: control/treatment split, randomization unit)
- **Duration:**
- **Primary metric:**
- **Secondary metrics:**

## Instrumentation

For correction-signal experiments, freeze the coarse-signal baseline, the
opportunity and exposure denominators, the channel observation window, and
an independently verifiable outcome. Specify how unknown follow-through,
abandonment, and changed intent enter the analysis.

- **Metric definitions:** (how each metric is computed)
- **Data sources:**
- **Measurement contract:** (link or reference product-analytics-and-measurement)

## Guardrails and Ethics

- **Guardrail metrics:** (at minimum: error rate, latency, domain-specific harm)
- **Stopping rules:** (guardrail breach, sufficiency, futility, time cap)
- **Ethical considerations:** (consent, data minimization, vulnerable populations)
- **Decision owner:**

## Decision Criteria

- **Ship if:** (what combination of evidence constitutes a ship decision)
- **No-ship if:** (what would block the ship decision regardless of primary outcome)
- **Inconclusive if:** (what range of outcomes means we need more evidence)

## Results (filled after experiment)

- **Observed effect:**
- **Statistical evidence:** (effect size, confidence interval, p-value or posterior — from data-scientist)
- **Guardrail status:**
- **Qualitative observations:**

## Decision (after the experiment)

- **Finding:** (supporting / contradictory / inconclusive, with guardrail status)
- **Action and scope:** (record all applicable actions such as revise ranking, stop, escalate a fixed term or collect more evidence)
- **Rollout decision, if in scope:** (ship / no-ship / hold for evidence)
- **Rationale:**
- **Decision owner sign-off:**
