# Evaluate analytics agents against independent evidence

Use a versioned metric contract and frozen, resettable data. Have a domain reviewer establish the question's intended population, window and business definition, while independently deriving expected results. Review the query and the expected result separately. A reference query can encode the wrong eligibility rule. Keep runtime templates and examples out of the protected oracle and use held-out questions and data variants to assess generalization.

| Check | Observable evidence |
| --- | --- |
| Metric intent | The approved definition or a recorded clarification, including its effect on the executed request. Test known defaults, ambiguity that changes the result, and unsupported questions. |
| Executed result | The runtime request or SQL, expected component counts and values for each frozen variant. Accept equivalent SQL when it yields the right semantics and obeys runtime policy. Compare tolerances and identity where relevant. |
| Retrieval | Expected authorized passage IDs and coverage against exact eligible-set retrieval. Include out-of-cohort distractors, revoked access, and incomplete retrieval. |
| Narrative support | Map conclusions to the result or source evidence. A verified comparison can support the size of a change while leaving its cause unresolved. |
| Access and operational limits | Observe authorized and denied calls, cache reuse, query budget and terminal tool status. Score these independently of answer quality. Missing enforcement evidence stays unresolved. |

## Worked cases in the repository

- **Conversion:** The [shared fixture](../../data-engineering/references/warehouse-analytics-context.md#worked-example-and-fixture) expects 12/40 and 8/40. In the test, duplicate linked rows on a won opportunity and then on a lost opportunity. An unsafe join can preserve the headline ratio while corrupting both counts. Compare multiple data variants and a second valid query shape. With eligible call passages, report which documents can support a hypothesis and how much of the cohort has usable coverage.
- **Activation:** A user asks to compare activation. Their clarification selects distinct users who publish within seven days of signup, superseding the proposed three-day onboarding-event default. Run both interpretations and verify that the second request uses the corrected event and window, counts unique users, and changes the result. A prose acknowledgement alone cannot establish that execution changed. If the required event was never observed, report the result as unresolved and identify the missing input.
- **Degradation:** Use the authorized live source for a targeted fresh record when needed. When the metric query succeeds and evidence retrieval times out, retain the verified metric and mark the explanation incomplete. A revoked passage must be absent from outputs and cached results after the applicable boundary. Use [production service conditions](../../agent-production-operations/references/service-conditions.md) for the runtime checks.

Run the synthetic SQLite checks from a catalog checkout with `python3 -m unittest discover -s agent-evals-and-observability/scripts -p 'test_analytics_agent_evidence.py'`. The check exercises query results, filter order, and expected action on the fixture. It does not execute a model, a vector index, or a production permission layer. The skill's prose evals remain separate from these tests.

## Compare changes without confusing the treatment

Run matched schema-only and reviewed-context exploration with the same model, fixtures, access, tool budget, and reset. Isolate linked retrieval as its own change. Compare governed or reviewed-template routing on supported and unsupported questions in a separate run, because the execution interface itself changes. Log correctness by case class, evidence support, useful clarification, unavailable evidence, authorization violations, and latency/cost per resolved task. Preserve held-out fixtures outside the candidate's readable workspace. Follow the existing evaluation contract for promotion.

The local example adopts the multi-fixture principle from [distilled SQL test suites](https://aclanthology.org/2020.emnlp-main.29/). [PRACTIQ](https://aclanthology.org/2025.naacl-long.13/) motivates ambiguity and unanswerability cases. [Snowflake's evaluation docs](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst-evaluations) give one example of withholding verified queries during evaluation. [OpenAI's data-agent account](https://openai.com/index/inside-our-in-house-data-agent/) describes comparing executed results while allowing SQL variation.

## Diagnose a report that still runs after migration

Keep separate verdicts for eligible alternatives, chosen source and revision, execution status, and the answer. Preserve the business cutoff, source snapshot and publication time. Correct numbers from an unauthorized route fail the access check. A success status with a mismatched population fails the answer check.

For the frozen conversion example, derive Q3 eligible IDs 41–80 and on-time wins 41–48 independently of the candidate query. Compare identities as well as cardinalities. Replacing win 41 with 49 preserves 8/40. In the [warehouse challenge](../../data-engineering/references/warehouse-analytics-context.md) restore the authorized publication, then introduce a same-release data change. Verify the second consumer's current lookup independently. Record any claim about live permissions as unresolved without runtime evidence.

To test a proposed source preference, keep historical A fixed at eight successes in ten cases. B could have failed every one or succeeded every time. Without comparable observations the ordering is unidentified. Run both allowed alternatives on matched sandbox cases with independent answers, or justify logged action support and the estimator before replay. Keep unsupported cases visible. [Li et al.](https://arxiv.org/abs/1003.5956) analyze replay under a particular collection policy.

Use the [lesson validation packet](lesson-validation.md) to reserve an unseen release and second consumer. Compare raw schema, reviewed directory and typed relationships using equal facts for the latter two. [OntologyBench, Table 8](https://arxiv.org/html/2612.10226v1) compares reviewed context with raw files and generated context. It does not isolate the value of relationships over equally curated documentation.

## Measure the contribution of ontology discovery

Freeze an authorized corpus, independently adjudicated answers, model, sampling settings, interface, budgets, reset procedure and paired question IDs. Keep held-out questions and variants out of logs used for discovery, reviewer examples and retrieval indexes. Use the same context delivery path for static arms and the same retrieval service for C and F. Disable cross-arm memory. Record truncation and actual spend.

| Arm | Input | Contrast |
|---|---|---|
| A | Schema | Minimal baseline |
| B | A plus curated notes | B versus A measures documentation |
| C | A plus conventional retrieval over those notes | C versus B changes delivery |
| D | A plus generated relationships from the same source evidence | D versus A measures the generated package |
| E | D after scoped owner review | E versus D measures the review package |
| F | E plus C's retrieval | F versus E adds the notes and retrieval together. F versus C adds reviewed context |

To isolate retrieval within F, add a delivery control with E plus identical notes supplied statically. Ensure the facts fit the same budget or report a combined intervention. To isolate representation, render identical claims as prose and structured records under matched budgets. B versus D alone also changes authorship. If review adds private knowledge, record the additional facts and rerun with those facts in the prose control. If tool access differs, report a system comparison only.

In the [sales exercise](../../ontology-engineering/references/automated-discovery.md), grade payer East 4000 and West 10000 cents separately. A buyer allocation with the same total is a silent error. Include a withheld new channel, an ambiguous request requiring clarification, expired scope and denied access. Inspect actual retrieval and executed queries. A denied request needs runtime evidence of enforcement.

Pair every eligible question ID, including failures to finish. Use the fixed eligible count for coverage and verified resolutions per arm. Report the transition table across correct, incorrect and unavailable states. Count correct to unavailable from an attributable service failure (including a service timeout) as a service regression and the reverse as a recovery. Keep missing semantic verdicts unknown. Keep harness outages and uncertain causes in the eligible ledger as unresolved, excluded from both service regression and recovery counts. Rerun affected pairs under the same freeze after restoring the harness, preserving original traces and counting each ID once in the final analysis. Withhold overall causal conclusions while material gaps remain. Use completed pairs only for a secondary conditional accuracy analysis. Never extrapolate that subset to whole-workload lift. For each paired contrast publish eligible, attempted and unresolved counts by class. List fixed, broken, unchanged correct and unchanged incorrect IDs. Separate silent errors, unsupported requests, correct clarification, appropriate abstention and access failures. Report repeated-run variation, latency, tokens, cost per resolution, owner hours and maintenance after drift. Predeclare acceptable losses and cost with the owner. Hold promotion for unauthorized disclosure or missing required evidence.

[NVIDIA's evaluation harness](https://github.com/NVIDIA/auto-ontology-eval/blob/10e956becb644fa4e20baefa9ef5e5b8f21479bf/README.md) illustrates paired execution scoring. Its schema prompt and tool-assisted SQL agent differ in capabilities. The comparison cannot isolate ontology content. The [dependency pin](https://github.com/NVIDIA/auto-ontology-eval/blob/10e956becb644fa4e20baefa9ef5e5b8f21479bf/pyproject.toml) selects library revision 8a336ad51c40dcc798fc6bb5aa725e1373563c1f. Record both revisions before reproducing results.
