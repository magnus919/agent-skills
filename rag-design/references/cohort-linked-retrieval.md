# Retrieve evidence within a business cohort

When a question joins measured behavior and text, establish the structured population first. For enterprise pipeline conversion, resolve the approved metric, quarter, observation window, and mature opportunity IDs. Link calls or passages through stable opportunity and source IDs. Apply both the analytical cohort and the caller's current document and fragment access before candidate content can reach the agent. A relevant passage can be ineligible. Passage count is also a different denominator from opportunities with calls.

## Check what the retrieval engine actually does

1. Compute exact ranking over the authorized eligible set on a frozen sample. Define ties, top-k, the expected document or passage IDs, and the eligible set's size. A complete but empty eligible set is a different outcome from a timed-out or incomplete search.
2. Compare the deployed plan with that reference. Record candidate recall, excluded and returned IDs, query/index options, latency, and the effect of selective filters. Test a case where highly ranked out-of-cohort passages fill all global candidate slots. Applying a filter after global top-k can make the eligible corpus look empty. Verify actual index behavior rather than inferring it from the SQL's shape.
3. Verify authorization independently of ranking. Recheck before material leaves the serving system when cached content or access may have changed. Test denial and revocation as well as allowed retrieval. See [authorization and tenancy](authorization-and-tenancy.md) and [privacy engineering](../../privacy-engineering/SKILL.md).
4. Report the size of the authorized document coverage, its unit, and any gaps. Cite retrievable original source passages. Top-ranked passages can illustrate a hypothesis. Estimating prevalence calls for a defined population, denominator, and sampling or enumeration approach. If only the metric is verified, return that result and name the evidence gap in the explanation.

The [shared example](../../data-engineering/references/warehouse-analytics-context.md#worked-example-and-fixture) uses a warehouse cohort. The [analytics eval walkthrough](../../agent-evals-and-observability/references/analytics-agent-evaluation.md) adds synthetic passage IDs, scores, and a revoked access case. Choose a colocated or external index based on query semantics, refresh and deletion requirements, permission parity, latency, and cost.

The talk's SQL slide is a useful post-filter challenge. BigQuery documents index-specific conditions for pre-filtering. pgvector documents approximate index filtering after the initial scan and controls for iterative scanning. Test the deployed version and configuration before making a recall claim. [SQL slide at 20:30](https://youtu.be/sMkeP2FQWbc?t=1230) · [BigQuery vector index filtering](https://docs.cloud.google.com/bigquery/docs/vector-index#pre-filters_and_post-filters) · [pgvector filtering](https://github.com/pgvector/pgvector#filtering)

## Which source could actually answer this?

Write the decision and cutoff first. For a current opportunity status, use an authorized record lookup by ID. For conversion, resolve the approved cohort and snapshot. For an explanation, find the decision record, policy version in force and passages supporting that particular decision. A current support article can rank first and still describe the wrong rule.

| Need | Start with | Counterexample to test |
|---|---|---|
| One record or exact policy clause | Direct lookup or lexical search with version constraint | A retired clause repeats the exact wording |
| Paraphrased explanation | Vector or hybrid retrieval over eligible text | Similar text concerns a different opportunity |
| Frozen population | Approved structured query | Today's replica excludes closed records |
| Decision → policy revision → supporting paragraph | Traverse typed references, then retrieve within the linked revision | A missing revision link breaks the explanation even if the paragraph looks plausible |

For each required link, check entity identity, effective interval and caller scope. When a bridge is missing, report the last supported conclusion and the missing evidence. Search outside the catalog only within explicitly permitted sources. An access denial cannot justify expanding scope. Distinguish a completed empty search of a known population from an incomplete catalog, timeout or withheld evidence. Avoid revealing restricted metadata.

### Compare representations fairly

Freeze the same source versions, caller, labels, model and budget. Compare an approved directory with explicit relationships conveying the same facts. Include direct lookups, multi-hop cases, conflicting revisions and questions with no usable evidence. Count eligible sources found over expected eligible sources separately from supported passages over returned passages. Report zero denominators separately. Also count requests with usable evidence over all requests, unsupported answers, correct abstentions, access failures, refresh cost and latency. Inspect disagreements per task family before pooling.

A narrow index finding one useful document on each of two out of ten questions can have perfect passage precision and only 20% request coverage. [A comparison of metadata-rich discovery and open search](https://arxiv.org/abs/2605.28787) used different corpora. [RAG vs. GraphRAG](https://arxiv.org/pdf/2502.11371) motivates splitting factual and multi-hop workloads. Neither establishes which store this application needs. Retain the simpler lookup where it solves the task.
