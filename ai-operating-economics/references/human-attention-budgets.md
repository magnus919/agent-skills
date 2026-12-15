# Allocate attention before ranking

Ask the reviewer for available minutes after other commitments. Reserve capacity for urgent work and randomly audited omissions. Estimate time by class including context switching. For a 60 minute shift with ten minutes reserved for escalation and ten for audit, eight five-minute findings fit. A longer investigation displaces multiple items. Route emergencies immediately to the named fallback if the reserve is exhausted. Revisit deferrals before their harm deadline.

## Same synthetic queue, five policies

Consider 500 candidates, ten equal review slots, one urgent outage at arrival 400, eight credible high-impact defects at 401–408 and 491 minor issues. Historically minor issues receive the most clicks. Assume the outage has little history and uncertain reach. These are illustrative choices, not measured performance.

| Policy | First ten decisions | Blind spot |
|---|---|---|
| Arrival | Ten minor issues | Late urgent work waits |
| Static severity | Outage plus nine oldest minor issues if defects were mislabelled low | Stale labels |
| Historical engagement | Ten familiar easy fixes | More clicks can hide a missed outage |
| Expected impact | Eight defects and two minor issues if uncertain reach scores near zero | Unknown harm is discounted |
| Hybrid | Outage through mandatory escalation, eight defects and one random remaining candidate | Small audit sample gives weak precision about the tail |

Show the shortlist rationale, displaced work, next review date and remaining uncertainty. Compare policies on identical eligible demand and reviewer minutes. Route exposure analysis to product-analytics-and-measurement and ranking audits to agent-evals-and-observability.
