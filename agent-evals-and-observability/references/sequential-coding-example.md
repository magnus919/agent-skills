# Worked sequential coding evaluation

Compare the current workflow against a single change, such as delivering an
advisory report on changed functions. Freeze the repository start, both workflow
revisions, model and harness versions, tools, budgets, and context policy. In
this example each new task starts with fresh conversation and the arm's own
workspace. Keep the expected test outputs and grading harness with the evaluator.

| Step | Requirement shown at the step | Grading scope |
| --- | --- | --- |
| 1 | Export single-currency invoice totals to CSV. | USD amounts, header, and totals. |
| 2 | Add mixed currencies and retain one total per currency. | New mixed-currency example plus step 1. |
| 3 | Subtract refunds from the corresponding currency total. | New refund example plus steps 1 and 2. |

At each checkpoint retain the chain and arm IDs, parent and candidate content
receipts, input and grader revisions, new-behavior verdict, cumulative verdict,
repair attempts or interventions, elapsed time, and structural observations.
Distinguish failed checks, missing evidence, and a rejected lineage. Record
repair effort and runtime separately when an experiment measures them.

| Offline control | Current feature | Cumulative evidence | Lineage |
| --- | --- | --- | --- |
| Synthetic correct sequence | Pass at all three steps | Pass at all three steps | Accepted |
| Refunder emits only currencies with a refund | Step 3 passes | Steps 1 and 2 regress | Accepted |
| Step 3 leaves refund support unimplemented | Step 3 fails | Steps 1 and 2 still run and pass | Accepted |
| Step 3 restarts from the shared initial code | Irrelevant to qualification | Ineligible | Rejected before grading |
| Prior-contract checks skipped at step 3 | Step 3 passes | Unresolved | Accepted |

From a catalog checkout, run
`python3 agent-evals-and-observability/scripts/test_sequential_coding_example.py -v`.
The trusted, synthetic source in that executable example simulates candidate
snapshots. The grader runs a separate CLI process and compares actual CSV output.
An evaluator hashes the candidate before and after each edit. For production
evaluation, have the runner observe the actual pre-edit tree and keep receipts
outside candidate control. A matching hash of the example's single source file
only establishes lineage for that file. Use a complete candidate Git tree or
declared workspace manifest for a multi-file evaluation.

The design draws on successive workspace snapshots and prior-requirement checks
in [SlopCodeBench v2](https://arxiv.org/html/2603.24755v2) and the dependent task
pairs in the [two-step PR study](https://openreview.net/pdf/27d79bcbcebc1802564722c5a2cb4f4aea638643.pdf).
The offline example qualifies the test and lineage patterns on synthetic cases.
Real workflow comparisons need a representative chain set and paired runs.
