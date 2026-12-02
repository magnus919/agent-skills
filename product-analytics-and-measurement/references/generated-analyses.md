# Measurement contracts for generated analyses

Identify the question, the decision it supports, and the applicable metric definition. Use a documented default when it answers the question, and state the assumption if it affects interpretation. Ask a focused question when plausible meanings would change the comparison or action. If useful evidence can be provided before clarification, label the part that is provisional. Carry the answer to the clarification into the executed query or metric request.

## Pipeline conversion walkthrough

The [shared synthetic example](../../data-engineering/references/warehouse-analytics-context.md#worked-example-and-fixture) defines enterprise conversion as the count of mature enterprise opportunities won within 30 calendar days of opening divided by the count of mature enterprise opportunities opened in the quarter. It uses `enterprise-conversion-30d` v1 with a 2026-10-15 UTC observation cutoff.

- **What changed?** Prior quarter 12/40 (30%). Current quarter 8/40 (20%). The change is minus 10 percentage points. State the half-open cohort dates, observation cutoff, governed definition or query reference, and freshness of the contributing data. Keep the numerator and denominator visible.
- **Where did it change?** Compare supported segments at compatible grain and maturity. Preserve denominators and identify small or incomplete cohorts. A composition change and a within-segment change can coexist.
- **Why did it change?** The conversion fixture establishes the measured change. Linked evidence can suggest mechanisms if it covers the relevant population. Report coverage and provenance, and label proposed mechanisms as hypotheses until the evidence supports attribution. Route causal design to [data science](../../data-scientist/SKILL.md).

## Match the artifact to its use

| Artifact | Minimum useful evidence |
| --- | --- |
| One-off answer | Metric and version or named governing definition, comparison windows, counts and result, as-of date, freshness, key caveats, and a reference the caller can inspect. |
| Shareable analysis | The one-off evidence plus reproducible query or versioned result reference, source and eligibility details, and sharing scope for derived results. |
| Recurring report | The shareable evidence plus an owner, update cadence and staleness expectation, definition change and deprecation policy, access review on refresh, and behavior when a dependency is missing or stale. |

When a query times out or evidence is stale, state the affected claim and report only what remains verified. A verified headline may coexist with an unresolved explanation. Reuse the existing dashboard contract for recurring decisions and route service recovery to [agent production operations](../../agent-production-operations/references/service-conditions.md).
