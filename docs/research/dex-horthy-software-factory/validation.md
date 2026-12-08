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
