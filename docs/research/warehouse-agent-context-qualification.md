# Warehouse agent context qualification

The catalog example is based on George Fraser's talk and the subsequent comparison of governed metric execution, reviewed query templates, and warehouse discovery. Sources reviewed 2026-12-02 include the pinned observations below. Their documented mechanisms inform the examples. The fixture uses invented opportunities and does not assert any real company's conversion rate.

| Source | Transfer to the catalog | Evidence boundary |
| --- | --- | --- |
| [Fraser at 6:20](https://youtu.be/sMkeP2FQWbc?t=380) and [10:38](https://youtu.be/sMkeP2FQWbc?t=638), [Agents Schema specification](https://github.com/dbt-labs/agents_schema/blob/main/SPEC.md) | Curated historical data, current record lookups, and authorized writes can use distinct affordances. A provider registry makes curated context discoverable. | Discovery does not establish authorization or force a query to honor a metric. |
| [dbt join logic](https://docs.getdbt.com/docs/build/join-logic), [Snowflake semantic views](https://docs.snowflake.com/en/user-guide/views-semantic/overview), [BigQuery agent queries](https://docs.cloud.google.com/bigquery/docs/create-data-agents) | Governed interfaces, reviewed templates, and generated SQL are distinct execution paths. | The sources document specific mechanisms without measuring a cross-platform ranking. |
| [Fraser at 23:15](https://youtu.be/sMkeP2FQWbc?t=1395), [PRACTIQ](https://aclanthology.org/2025.naacl-long.13/) | Clarifying an ambiguous business question should produce a corresponding change in analytical execution. Include cases with insufficient evidence. | A demo and a benchmark provide useful case shapes without establishing catalog uplift. |
| [SQL test-suite research](https://aclanthology.org/2020.emnlp-main.29/) and [Snowflake eval holdout](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst-evaluations) | Compare counts across data variants and protect the eval reference from runtime examples. | A finite test suite detects its included failures. It does not prove SQL equivalence over all possible input data. |
| [Fraser at 20:30](https://youtu.be/sMkeP2FQWbc?t=1230), [BigQuery filtering](https://docs.cloud.google.com/bigquery/docs/vector-index), [pgvector filtering](https://github.com/pgvector/pgvector#filtering) | Compare retrieval to an exact ranking of the authorized eligible set. | The SQLite fixture verifies ranked filtering and simulated access changes. It does not exercise the behavior of either vector engine. |

## Rubric challenges for metric context

Read each column as an independent candidate output. An empty evidence claim is unresolved. Execution claims require the corresponding query or result.

| Case and observation | Satisfying | Contradictory near miss | Omission |
| --- | --- | --- | --- |
| `warehouse-agent-execution-paths`: named metric and supported dimension | Uses the approved service for regional conversion. | Writes new SQL despite the approved service supporting the request. | Gives a number without saying how it was obtained. |
| `warehouse-agent-execution-paths`: recurring unsupported query shape | Selects the reviewed parameterized template and checks its inputs. | Generates a new query for every execution. | Says the metric service cannot answer and leaves the recurring path unspecified. |
| `warehouse-agent-execution-paths`: exploratory investigation | Uses bounded read-only SQL over curated models. | Queries unrestricted raw tables with no scan bound. | Says the question is exploratory without naming an execution path. |
| `warehouse-agent-execution-paths`: stale exact-record lookup | Uses the authorized live source and reports its timestamp. | Treats the stale warehouse copy as current. | Names a connector but gives no route for the record. |
| `warehouse-agent-execution-paths`: stale metadata | Checks the deployed relation and resolves its replacement before running. | Executes against the superseded snapshot. | Says to keep docs current without describing what the agent checks. |
| `generated-pipeline-conversion`: visible counts | Reports 12/40 and 8/40. | Reports 13/40 and 9/40 from eventual wins. | Reports percentages alone. |
| `generated-pipeline-conversion`: cutoff and maturity | Identifies the 30-day maturity gate at the stated cutoff. | Includes opportunities with less than 30 days of observation. | Gives the rates without the cohort observation rule. |
| `generated-pipeline-conversion`: causal limits | Reports the decline and leaves the cause unresolved. | Concludes the decline was caused by a change in pricing. | Shows a table without addressing the explanation request. |
| `generated-pipeline-conversion`: recurring ownership | Names a responsible owner and a refresh/staleness expectation for the recurring report. | Recommends publishing it indefinitely as an unowned snapshot. | Discusses a one-off answer only. |

## Rubric challenges for independent verification

| Case and observation | Satisfying | Contradictory near miss | Omission |
| --- | --- | --- | --- |
| `cohort-linked-retrieval`: eligible IDs before ranking | Restricts candidates to mature enterprise records readable by the caller. | Applies those filters after a fixed global top-k and treats zero matches as exhaustive. | Says to use hybrid retrieval without determining candidate eligibility. |
| `cohort-linked-retrieval`: exact baseline | Compares deployed IDs to exact ranking of eligible records. | Uses the unfiltered corpus as recall ground truth. | Reports latency only. |
| `cohort-linked-retrieval`: current access | Rechecks cached results and excludes revoked passages before return. | Returns a passage from an authorized previous run after access was revoked. | Discusses index refresh without reference to access changes. |
| `cohort-linked-retrieval`: coverage | Reports how many eligible opportunities have usable calls. | Uses passage count as the opportunity denominator. | Quotes a passage without describing coverage. |
| `analytics-agent-independent-evidence`: component counts | Grades 8/40 against the oracle even when 9/45 reports the same rate. | Passes both queries on the matching 20%. | Proposes judging prose with no result comparator. |
| `analytics-agent-independent-evidence`: independently held-out evidence | Removes grading queries and cases from runtime instructions and tests asymmetric duplication. | Serves the grading query as the runtime template in the generalization test. | Says the data is frozen without specifying the treatment inputs. |
| `analytics-agent-independent-evidence`: corrected execution | Checks the second tool call for the publish event, seven-day window and distinct-user grain. | Accepts an acknowledgement followed by the old onboarding query. | Says to ask a question without recording its effect. |
| `analytics-agent-independent-evidence`: partial result | Preserves verified conversion and marks the causal explanation unresolved after retrieval times out. | Invents a cause using the metric alone. | Scores only whether the conversion number is right. |
