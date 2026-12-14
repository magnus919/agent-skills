# Diagnose confident negatives before changing the model

Trigger when a specialist consistently rejects a relation, especially when escalation only sees low-confidence answers. Freeze the current route, model revision, question, evidence bundle, candidate generator, thresholds and labels. Log each change separately. Compare on identical inputs.

| Probe in order | Controlled test | Interpret the result |
|---|---|---|
| Definition | Ask two blinded domain reviewers to apply the same inclusion and exclusion rules | Adjudicate disagreements and version the definition before scoring |
| Evidence | Trace the known candidate from source through index, retrieval, filtering, assembly and truncation into the rendered request | Find the first loss. Distinguish absent source, indexing gaps, retrieval misses, filters and context truncation. If traces are unavailable leave attribution unresolved |
| Representation | Compare raw and rendered unit numbers, signs and effective dates | Repair lossy preprocessing and replay downstream cases |
| Question | Vary only the relation wording and explicit examples | Improvement on development pairs justifies a fresh test |
| Capability | Hold the qualified request fixed across candidate workers | Inspect error classes and abstention before choosing a worker |
| Routing | Replay the full roster including auto-rejected rows through alternate routes | Measure missed positives and fallback regressions at the actual review budget |

## Worked contrast

Under a hypothetical policy, simultaneous residence in the same verified dwelling supports a household link. It does not establish person identity. Use distinct decisions for each relation. Pair a street suffix variant with a different apartment, expired occupancy, shared business address and unknown unit. A missing required unit leaves the link unresolved. Never generalize this local policy to other datasets.

Split by connected family before tuning. Count false negatives among actual links and missed links among automatic negatives separately. Report identity-only and whole-family exact matches alongside relation counts. Review a probability sample of confident rejects as well as uncertain cases. Compare a direct worker, worker with selective escalation and proposal with independent checking against the same frozen references, including latency, coverage and all review costs.

Stop when the cause is isolated and the family-disjoint held-out set covers the intended deployment mix and every required risk slice meets its predeclared limits with adequate support. Include apartments, single-family homes, business addresses and missing units when in scope. Never promote on a pooled score alone. Otherwise hold the route and name the missing evidence. For a disputed key preserve both interpretations. Keep model-produced labels advisory.

[Southbridge’s study](https://www.southbridge.ai/blog/jev-entity-resolution) reports a wording change correcting 13 development examples. Those examples cannot establish transfer quality. Use the cascade qualification template for a new population.
