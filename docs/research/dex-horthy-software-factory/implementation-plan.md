# Plan to improve agent-assisted code maintenance

Baseline is GitHub main `b96d682ab566bee18d6b2da8d6ce611cb235a1c8`. Deliver two ready-for-review PRs in sequence. The first establishes how to measure successive changes. The second uses that design to qualify feedback on changed functions. The deliverable is merged catalog guidance with executable evidence for the worked example. Any claim of improved agent performance requires a separate, comparable live trial.

## Evidence behind the changes

- SlopCodeBench v2 carries each agent's workspace across 196 checkpoints on 36 problems and measures correctness, complexity concentration, and verbosity. Quality-oriented prompts improved starting quality in the tested conditions while deterioration persisted across checkpoints. The talk's 16.3% refers to a strict checkpoint result for one model and harness. Treat paper results and leaderboard entries as dated observations. [AI Engineer transcript](https://ai.engineer/code/2026/talks/dexter-horthy) · [SlopCodeBench v2](https://arxiv.org/html/2603.24755v2) · [leaderboard and definitions](https://www.scbench.ai/leaderboard)
- A controlled study of dependent PR pairs compared how agents completed the same follow-up task when starting from test-passing human- or agent-authored implementations. This supports testing follow-up work on the artifact a workflow actually produced. [Two-step PR study](https://openreview.net/pdf/27d79bcbcebc1802564722c5a2cb4f4aea638643.pdf)
- The *Metrics-in-the-Loop* preprint found that changed-function feedback lowered measured complexity concentration in the tested Commit0 and SlopCodeBench runs. Results on SWE-EVO were less consistent and correctness gains were unestablished. The intervention motivates an advisory pilot with independent behavioral checks. [Metrics-in-the-Loop](https://arxiv.org/html/2611.23817v1)

Existing guidance owns [intake and verification capacity](../../../harness-engineering/references/software-factory.md), [behavioral acceptance and engineering review](../../../spec-driven-development/references/factory-review-lanes.md), and [progressive rollout](../../../release-engineering/references/progressive-delivery.md). Use these as constraints. Visual previews, planning sized to rework, and linked decision records can inform the worked example when relevant. The talk and tool examples provide practitioner guidance for those practices.

## PR 1 · Evaluate a sequence of dependent changes

**Catalog owner** `agent-evals-and-observability` · **Estimate** One focused day plus review and CI.

1. Extend [evaluation design](../../../agent-evals-and-observability/references/evaluation-design.md) with a route for comparing coding-agent workflows over successive changes. Define a pinned initial tree, ordered requirements revealed one at a time, protected acceptance checks, matched budgets and tool access, a declared context-retention policy, and a workspace lineage per arm. Keep each arm's own artifact between checkpoints and freeze comparable inputs before the first run.
2. Use a dependency-free, synthetic invoice-export example. Start with single-currency CSV, introduce mixed currencies, then add refunds. Preserve earlier contracts unless an explicit requirement supersedes one. Record checkpoint, input and output revision, new behavior result, cumulative regression result, rework/time, diagnostics, and skipped or missing evidence. Keep interrupted chains in the outcome accounting. Summarize across chains when doing inference because steps within each chain are dependent.
3. Update the existing v1 eval manifest with a case that distinguishes a true chained comparison from independent tasks run on a reference tree. Add challenge examples where a changed implementation passes new tests and fails an earlier contract, and where a missing checkpoint leaves the cumulative result unresolved. Keep existing case IDs.

**Qualification.** Run the worked example offline against known-good and known-bad implementations, including a green current feature with a preserved-contract failure. Confirm the task and grading inputs are distinct, each recorded revision resolves, and replacing a checkpoint artifact is detectable. Reuse existing fixture and test conventions. Keep the research record and links to actual validation with this PR.

## PR 2 · Give agents scoped structural feedback

**Catalog owners** `harness-engineering` and `code-review` · **Estimate** One focused day plus review and CI. Drafting can overlap PR 1 review. Final integration and qualification use PR 1 after it merges.

1. Extend [verification and measured improvement](../../../harness-engineering/references/verification-and-improvement.md) and use the existing [harness experiment template](../../../harness-engineering/templates/experiment.md). Present changed function, before and after measurement, the affected responsibility or duplication, and a concrete review question. Compare the same workflow with and without that feedback, keeping the rest of the treatment fixed. Start with a low-cost diagnostic after a meaningful edit or checkpoint.
2. Extend [AI-generated change specifics](../../../code-review/references/defect-taxonomy.md#13-ai-generated-change-specifics) with a focused reviewer example. Separate a diagnostic from an actionable finding by tracing a real consequence such as duplicated refund rules that require synchronized edits. Demonstrate a legitimate complex function, pre-existing debt outside the diff, and a helper extraction that improves the number while preserving coupling. Treat third-party lint rules as sources of candidate checks for local calibration. [Mulroy's rules](https://github.com/dmmulroy/anti-slop) · [Factory's plugin](https://github.com/Factory-AI/eslint-plugin)
3. Update both existing v1 eval manifests. The harness case checks matched treatment, report contents and independent correctness evidence. The review case checks whether the reviewer identifies the downstream consequence and handles a misleading improvement. Preserve stable IDs and record positive, contradictory, and missing-evidence challenge outputs.

**Qualification.** Replay the PR 1 fixture on the merged baseline. Confirm the diagnostic identifies the intended change, the reviewer catches the metric-only repair, and a lower score cannot compensate for a cumulative regression. Record tool overhead and any unmeasured outcomes. Guidance can merge after contract qualification. Adoption in a real workflow requires a bounded, authorized trial across representative chains with a predefined correctness margin, reviewed maintainability outcomes, and timing and cost evidence. An inconclusive trial leaves the feedback advisory.

## Delivery and recovery

1. Before execution, refresh upstream main and check overlapping issues and PRs. Open or reuse two scoped issues as required for substantial changes. Link PR 2's dependency to PR 1 and give each PR a closing keyword. Work from isolated task directories under `/Volumes/tank01/magnus/codex-scratch/` after verifying the mount and write access. Preserve unrelated work and use hosted CI for heavy checks.
2. For each PR, run scoped format/link and changed-skill validation, eval schema and modified-skill coverage, the applicable case-review register check, and catalog and diff checks. Verify paired-eval selection includes every touched skill and inspect the offline smoke results. Keep fixture execution, grade completeness and semantic evidence distinct. The v1 manifest describes the review contract. The offline smoke covers runner mechanics.
3. Open ready-for-review PRs. Address applicable review findings and verify live branch rules, approvals, and required checks for the final head. If the base moves, refresh the branch and rerun affected qualification. Merge PR 1, verify its merge commit and relevant post-merge checks, then finish PR 2 against current main. Budget one review or CI retry cycle per PR. Recheck any stale evidence after retries and reserve time for the actual CI queue.
4. On final main, rerun the integrated fixture, verify both PRs and issue dispositions, and fast-forward local main when the checkout can be preserved. Record the merge SHAs, hosted and local validation, and the disposition of any optional live trial. Catalog publication follows the existing release process.

| Risk | Response |
| --- | --- |
| A benchmark metric becomes a de facto quality gate | Keep the default advisory and use the helper-extraction near miss. Remove or narrow a diagnostic that repeatedly misdirects review. |
| Shared fixtures contaminate the comparison | Freeze inputs and protected checks, trace parent and child revisions, and invalidate any crossed or replaced lineage. |
| A downstream example breaks after a revision changes | Hold that slice and requalify against the updated baseline. If a correction is needed after merge, revert or repair the affected reference, example, and eval together, then rerun downstream checks. |

The delivery is complete when both PRs are merged, the integrated fixture has been exercised from final main, and local main is synchronized or a specific preservation blocker is documented.
