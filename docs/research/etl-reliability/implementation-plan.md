# Implementation plan for data-engineering

Keep one methodology owner. Ship four independently reviewable changes in order. Paths below are relative to data-engineering. Keep the research bundle outside installed context. Put the supporting primary links, applicability conditions and verification dates beside each new example. No new runtime services.

## 1. Repair the incremental examples and decision path

- Replace the blanket ELT preference in references/etl-pipeline-design.md with a decision table for source fidelity, permitted landing zones, scale, latency, cost and recovery. Turn it into the entry point for full replacement, deltas and historical capture.
- Change references/dbt-patterns.md alongside it. Show separate bootstrap, bounded repeat, late correction, deletion and recovery paths. Preserve the simple strictly increasing append-only case with explicit preconditions. Include an existing empty table, null keys, mutable timestamps, stale versions and concurrent snapshot changes. Treat unguarded upsert and exposed truncate/reload as failure examples.
- Add references/incremental-and-cdc.md with snapshot handoff, transaction ordering, checkpoint ownership, log gaps, delete evidence, schema evolution, rebootstrap and versioned publication. Show when a column addition can pass and when a key/type change requires a new mapping and backfill.
- Update SKILL.md routes and README.md benefits. Preserve existing trigger vocabulary. Add specific triggers for backfill, ingestion and CDC within the description budget. Keep statistical analysis and ML model development excluded.
- Preserve incremental-load-pipeline-design. Split its bundled assertions. Require explicit delete evidence, safe replay and an independent reconciliation check. Accept justified alternatives to lookback. Record rubric changes and the strict timestamp near miss.

**Exit** — port the research fixture into scripts/test_incremental_examples.py. Run the actual supported SQL examples against pinned compatible engines or mark unexecuted dialects as illustrative. Compare ordered full results after two runs to a separately specified oracle. Demonstrate failure of the old examples and success of the new ones within their stated assumptions.

## 2. Teach extraction and pre-load transformations

- Add references/source-extraction.md for APIs, file drops and databases. Include opaque continuation versus durable sync state, retry limits, pagination during mutation, file completeness and snapshot consistency. Add references/preload-transforms.md using the settlement example from the brief. Include bounded-memory parsing, spill location, reference lookup versions, reject handling and destination contract checks.
- Add templates/source-contract.md and templates/batch-manifest.json with filled synthetic examples. Source contract fields include owner, scope, grain, permitted fields, consistency, maximum visibility delay or unknown, deletion signal, recovery horizon and fallback. Manifest fields include schema version, batch ID, immutable source versions, expected membership, counts, units, transformation revision and protected continuation reference. Keep secrets and raw rejected rows out.
- Add scripts/check_manifest.py. Accept local expected and observed JSON, compare required membership, versions, sizes and declared checksums. Detect duplicates before indexing. Reject malformed, ambiguous or incompatible evidence. Explain that comparing declared values does not authenticate files. No network or implicit directory traversal.
- Reuse data-cleaning for normalization decisions and data-architect for storage topology. Include a worked choice among a local parser, Arrow batches, DuckDB and distributed Spark using measured memory, shuffle and retry costs.

**Exit** — scripts/test_check_manifest.py covers exact match, missing/extra/duplicate/version mismatch, invalid input and empty expected scope. Add evals for empty pages with continuation, expired delta state and a restricted field in a malformed multiline file. Demonstrate that a benign extra column cannot silently enter the destination.

## 3. Make recovery and reconciliation executable

- Add references/orchestration-and-recovery.md with a crash table, interval dependencies, single-writer controls, retry budgets, downstream invalidation, backfill canary, cutover and rollback. Compare Airflow, Dagster and a scheduled script on the same repair. Route operational configuration to actual installed owners only.
- Add templates/replay-plan.md and templates/run-receipt.json. Include run and attempt IDs, interval, partitions, pinned inputs, previous and candidate versions, per-sink effects, status, outstanding work, evidence locators, reviewer and rollback target. Separate captured, validated, committed and published states. Extend templates/semantic-validation-matrix.md with receipt links. Keep existing AI acceptance and quarantine rules.
- Add scripts/reconcile_batch.py for two local streams of normalized expected and observed JSONL. Compare multisets by scope, stable record and line IDs, disposition, currency and exact minor units. Validate an independent nonempty control roster, distinguish approved exclusions, prevent silent coercion and report mismatches without raw values. Use bounded batches with documented limits and fail explicitly on overflow. Keep independent semantic derivation outside the comparator.
- Both CLIs use standard-library Python, deterministic JSON summaries, exit 0 for match, 1 for discrepancy and 2 for invalid or insufficient evidence. Keep output on stdout by default. A comparison never grants publication permission.

**Exit** — scripts/test_reconcile_batch.py covers equal totals with swapped amounts, duplicate lines, vanished classes, approved exclusions, absent evidence, invalid amounts and input limits. Add scenarios for failure after commit, concurrent old backfill and loss of retained source history. Confirm a Monday correction expands to seven dependent daily windows for the specified trailing sum.

## 4. Finish delivery, observability and behavioral qualification

- Add references/reverse-etl.md and templates/destination-contract.md. Cover matching, ownership, suppression, current consent, removals, retry lifetime, per-item readback and compensation. Include partial batch success, unknown outcomes and an unexpectedly empty audience. Keep examples simulated. Require explicit authorization for destructive operations.
- Extend references/data-quality.md with publication lag, oldest unresolved record, replay headroom, per-sink discrepancies, ownership and escalation. Map receipt identities to OpenLineage without requiring the service.
- Add a worked end-to-end recovery exercise. Replay settlement data after a committed warehouse write and failed downstream sync. Show the expected receipts, held outputs, corrected publication and residual risk.
- Keep vendor runbooks outside the methodology. Consider a separate named tool skill only when users need independent installation, executable operations and a distinct permission model. No placeholder links.

**Exit** — demonstrate that replay cannot restore a suppressed contact or repeat an unconfirmed external action. Compare baseline and candidate answers on held-out business scenarios. Record unresolved risks and reviewer decisions.

## Evaluation and release discipline for every change

1. Update evals/evals.json in each change using v1, stable IDs and one visible property per assertion. Keep trigger probes separate. Test direct requests, ambiguous requests such as “clean this feed,” and adjacent requests for database operations, statistical inference and contested identity.
2. Challenge each material assertion with a satisfying answer, a contradictory answer and omitted evidence. For example, a delete event with source version supports removal. Treating absence from one page as deletion contradicts it. Saying only “use merge” leaves it unshown. Check actual effects through execution traces.
3. Run focused script tests, then repository validation from the root in the existing development environment.

```sh
python3 -m unittest discover -s data-engineering/scripts -p 'test_*.py'
python3 scripts/check-skill-tests.py --check
python3 scripts/validate-evals.py
python3 scripts/eval-coverage.py --modified-from "$BASE_SHA"
ruby scripts/validate-skills.rb
ruby scripts/validate-skill-quality.rb
ruby scripts/gen-claude-marketplace.rb
ruby scripts/gen-codex-plugin.rb
ruby scripts/gen-llms-txt.rb
```

4. Set BASE_SHA to the reviewed base. Regenerate changed catalog outputs with the corresponding --write commands and rerun checks. Verify relative links, README sections, entrypoint size and reference limits. Preserve attribution. Check actual CLI help and error contracts before documenting commands.
5. Compare pinned baseline and candidate on identical held-out prompts and fixtures with recorded model and tool access. Require a reviewer to inspect omissions, data loss, duplicate effects, sensitive output and false success, plus regressions in existing SQL, AI and database cases. Keep schema validity, execution, semantic review and release decisions separate. Jev remains advisory. Hold any critical unexplained discrepancy. Revert the affected change together with its routes and generated metadata if it regresses prior behavior.

The commands and file additions above are proposed implementation work. Only the research reproduction has run.
