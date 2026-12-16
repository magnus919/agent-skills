# NVIDIA Auto Ontology qualification record

December 16, 2026 · Source review complete · Live qualification pending

Decision under test — does a repeatable operational workflow justify maintaining a dedicated tool skill? Keep the methodology vendor-independent while the deployment, controls and benefits remain unverified.

## Reproduction boundary

Use [Auto Ontology Eval 10e956b](https://github.com/NVIDIA/auto-ontology-eval/tree/10e956becb644fa4e20baefa9ef5e5b8f21479bf) with [its declared library](https://github.com/NVIDIA/auto-ontology-eval/blob/10e956becb644fa4e20baefa9ef5e5b8f21479bf/pyproject.toml) [8a336ad](https://github.com/NVIDIA/auto-ontology/tree/8a336ad51c40dcc798fc6bb5aa725e1373563c1f). The catalog's discovery example cites a different source snapshot. Do not silently replace the harness dependency. Capture resolved package and image digests, OS, hardware, provider, model and settings for each role.

The [sample](https://github.com/NVIDIA/auto-ontology/blob/8a336ad51c40dcc798fc6bb5aa725e1373563c1f/README.md) uses Wide World Importers. Local preflight found uv and Docker Desktop binaries but no responding Docker socket or configured shell key for the hosted sample. No service was started. No sample or production records were sent to a model. SQLite contrasts in the catalog are independent of NVIDIA software.

## Source findings to verify

- [Configuration](https://github.com/NVIDIA/auto-ontology/blob/8a336ad51c40dcc798fc6bb5aa725e1373563c1f/.env.example) separates reasoning, non-reasoning, embedding and reranking endpoints. The [chat client](https://github.com/NVIDIA/auto-ontology/blob/8a336ad51c40dcc798fc6bb5aa725e1373563c1f/auto_ontology/utils/llm_invoke.py#L222-L250) selects ChatOpenAI for openai/, azure/ and aws/ model prefixes and ChatNVIDIA otherwise. A configurable URL alone does not prove local compatibility.
- [Relationship discovery](https://github.com/NVIDIA/auto-ontology/blob/8a336ad51c40dcc798fc6bb5aa725e1373563c1f/auto_ontology/semantic/semantic_fk.py#L1675) can format sampled column values. [Reranking](https://github.com/NVIDIA/auto-ontology/blob/8a336ad51c40dcc798fc6bb5aa725e1373563c1f/auto_ontology/utils/rerank.py#L56-L75) can package the question and candidate passages. Treat all four endpoints as data boundaries until observed. These code paths do not prove a particular deployment transmitted data.

## Live evidence required

Use an isolated Compose project and synthetic data only. Record the permitted destinations, spend ceiling and cleanup owner before starting. Keep secrets outside the evidence bundle.

1. Follow the pinned quickstart. Record service health, elapsed setup time, peak RAM, disk, model calls and first successful query. Repeat from clean project state. Preserve sanitized failures.
2. Give synthetic schema names, samples, SQL literals and passages distinct markers. Record destination and marker presence per model role using an authorized test endpoint. Try local endpoints with external egress denied. Check structured output, embeddings and reranking separately. Stop on an unexpected destination or budget overrun.
3. Load the [sales fixture](../ontology-engineering/fixtures/sales.sql) into a separate test schema. Save proposed keys, rankings, supporting fields and absent candidates. Compare to both true role bindings and the false unscoped match. Record whether the ambiguous request elicits clarification.
4. Correct the payer definition under an authorized reviewer. Verify the reader cannot certify. Read back revision and effective scope. Warm an East-only reader's cache, revoke that grant and verify denial on replay. Separately retain an authorized all-region control. Verify payer East 4000 and West 10000 cents on v1. Warm a separate cache entry for this control and confirm a hit with trace evidence. Substitute payer_v2 under the same binding and confirm directly that its raw allocation flips. While v2 is active, first replay the identical authorized request with caching enabled before any refresh can hide a stale hit. Require trace evidence that v1 was invalidated or bypassed before reuse. Serving a stale v1 result fails even if the numbers look right. Then issue a fresh uncached question with the authorized control. If caching cannot be observed, leave the cache check unassessed. Inspect the resolved binding, invalidation and results. A silent reversal fails. Require explicit suspension or evidence of a correct alternate source. A permission denial leaves drift untested. Restore v1, renew approval and replay the control.
5. Export a reviewed baseline with both an authorized and a denied test identity through the supported interchange path and import into an empty target. Compare identifiers, direction, scope, approval, formulas and denied access. On the target require a fresh authorized query to reproduce both regional amounts and the denied identity to receive no data. Compare with the same calls on the source. Record unsupported fields and manual repairs. Missing import capability leaves portability unresolved.
6. Run the [matched comparison](../agent-evals-and-observability/references/analytics-agent-evaluation.md#measure-the-contribution-of-ontology-discovery) on sealed questions. Log costs and time for review and drift repair. Retain paired outcomes, regressions and abstentions. Report external harness results separately.
7. Stop only the isolated services, retire temporary grants and check for remaining project resources. Preserve redacted evidence. Obtain explicit authorization before deleting persistent volumes.

Reconsider a tool skill only with repeatable setup, a stable operational interface, meaningful troubleshooting needs, measured utility against simpler alternatives and a tested helper with reproducible checks. If evidence remains missing, record that uncertainty.
