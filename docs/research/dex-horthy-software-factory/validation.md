# Validation record

## Sequential coding example

The committed invoice-export fixture uses a single source file as the candidate
artifact. Its protected checks run the candidate as a separate Python process
and compare the CSV returned for each checkpoint's inputs. The evaluator
compares SHA-256 receipts of the observed pre-edit file and preceding output.
The synthetic candidate edits and grader are kept separately in the fixture.

`python3 agent-evals-and-observability/scripts/test_sequential_coding_example.py -v`
passed the five controls. The good chain retained all behavior. The refund-only
variant passed the latest case and failed both earlier cases. A failed refund
check still ran both earlier contract checks. A reset was rejected before
grading, and omitted earlier checks produced an unresolved cumulative result.
These results qualify the example on trusted synthetic
inputs. No model was run and the fixture is not an isolation boundary for
untrusted candidate code.

The [case-review table](../../../agent-evals-and-observability/evals/sequential-coding-challenges.md)
shows what would satisfy, contradict, or omit each rubric assertion. It is a
review aid. Behavioral evidence for skill-guided model responses remains open.

One local replay produced these observed candidate receipts and check results.
The hashes below are SHA-256 prefixes for display. The executable check compares
the entire digest. Elapsed time includes writing the candidate and launching
the check processes. The snapshots are prewritten, so the replay has no agent
repair or intervention measurements.

| Control and checkpoint | Observed input → output | Latest | Cumulative | Elapsed |
| --- | --- | --- | --- | --- |
| All replayed chains, single currency | `45f89ad0ce24` → `eff95dabbb77` | Pass | Pass | 19–20 ms |
| All replayed chains, mixed currencies | `eff95dabbb77` → `26b496cc0278` | Pass | Pass | 37–39 ms |
| Correct refunds | `26b496cc0278` → `726c565dc372` | Pass | Pass | 59 ms |
| Refund-only regression | `26b496cc0278` → `77716d8c7a80` | Pass | Fail | 56 ms |
| Correct candidate with prior checks omitted | `26b496cc0278` → `726c565dc372` | Pass | Unresolved | 18 ms |

## Changed-function feedback and review

From the catalog root, run
`python3 harness-engineering/scripts/test_changed_function_feedback.py -v`.
The replay reuses the single- and mixed-currency snapshots and the protected
checks above. It exercises two refund implementations whose current and
earlier checks pass. The analyzer counts `if` statements per top-level function
as a fixture diagnostic. Cyclomatic complexity uses a different definition.

| Snapshot | Diagnostic | Observed behavior |
| --- | --- | --- |
| Mixed currencies, before refunds | `export` has zero `if` statements | Original checks pass. |
| Refund branches in `export` | `export` rises from zero to one | All three checkpoint contracts pass. |
| Both branches extracted | `export` falls to zero and `net_amount` has one | All three checkpoint contracts pass. The two refund computations survive. |
| Pending-refund rule changed in just one branch | `export` remains at zero | Pending totals are USD 20 and EUR 17, which violates the follow-up contract for EUR. |
| Shared rule for all currencies | `export` remains at zero and `net_amount` has one legitimate status condition | Original checks pass. Pending totals are 20 and settled totals are 17 in both currencies. |

A local Python 3.13.6 arm64 measurement of `branch_counts` over the refund
snapshot took a median of 84 ms per 1,000 calls across seven repeats (range
84–85 ms rounded). This measures the in-memory AST diagnostic only. Report
delivery, agent runtime, cost, reviewer effort, and field effectiveness remain
unmeasured. The replay supplies a confirmed behavior near miss and a concrete
review finding. It does not infer reviewer detection rates or support a new
blocking threshold.

[Harness case review](../../../harness-engineering/evals/changed-function-feedback-challenges.md)
and [code-review case review](../../../code-review/evals/refund-rule-refactor-challenges.md)
give satisfying, contradictory, and missing-evidence examples for the new
assertions.
