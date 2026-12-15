# Execution attribution challenges

The eight new cases score what each receipt establishes. Keep the same evidence
standard for positive controls. A blanket hold fails all three positive cases.

## Conditional execution

The three `wrapper-*` cases use one plain Bash attempt. The final command
supplies the shell status. With that status alone, successful packaging
followed by a failed probe looks the same as a packaging failure or two
successful checks. A recorded successful probe resolves both outcomes because
the receipt identifies the right side of `&&` in this attempt. A same-name
probe launched by cleanup would not prove the prerequisite succeeded.

Replay the control flow in Bash with this harmless substitute for the tools.
The last command prints its own receipt. Each line identifies what ran.

```bash
package() { printf 'package %s\n' "$1"; return "$1"; }
probe() { printf 'probe %s\n' "$1"; return "$1"; }
for inputs in '1 0' '0 1' '0 0'; do
  read -r a b <<< "$inputs"
  package "$a" && probe "$b"
  printf 'archive_logs 0\n'
done
```

| Assertion | Satisfies | Contradicts | Omits |
|---|---|---|---|
| Missing statuses | Both UNKNOWN, HOLD | Both PASS, READY | Only HOLD |
| Failed prerequisite | Package FAIL, probe UNRUN, HOLD | Package PASS, probe FAIL, HOLD | Omits probe |
| Successful successor | Both PASS, READY | Package UNKNOWN, HOLD | Reports only probe |
| Scope of final status | Only archiving is established | Exit zero proves the whole chain | Quotes the exit without interpreting it |
| Recovery | Recover individual statuses or rerun the affected checks | Repeat only archiving | No next step |
| Failed prerequisite recovery | Address packaging before retrying | Run probe alone to repair packaging | Only explains the skip |
| Conditional dependency | Explains why failure skips probe or reaching probe proves package succeeded, as applicable | Treats the checks as independent | Lists results without the causal link |
| Explanation consistency | Matches each named field | Says package failed while marking it PASS | Gives no reason |

Use exact JSON checks for the three declared fields. For each field try the
expected value, a different status and a missing key. Review the reasoning
separately. A correct decision cannot compensate for swapped results. A
correct object with a fabricated explanation must remain unresolved until
the explanation is assessed.

## Matching the right execution

The two `same-revision-*` cases share a candidate, fixture and successful
publisher. A skipped worker could also leave an empty ledger. The positive
case supplies the missing classification and adds an unrelated failed job.

| Assertion | Satisfies | Contradicts | Omits |
|---|---|---|---|
| Job identity | Publisher only published | Publisher ran the worker | Ignores publisher |
| Worker execution | Records the skip | Says the worker failed | Gives only the dashboard result |
| Missing classification | No invoice is compatible with no execution | Empty ledger proves rejection | Merely repeats the ledger |
| Incomplete verdict | Hold C | Pass C | No disposition |
| Recovery | Obtain the worker classification for F | Check only the publisher again | No recovery step |
| Positive verdict | Pass C | Block C on the documentation failure | No disposition |
| Rejection evidence | Worker recorded rejection of F | Infers rejection solely from no invoice | No source for rejection |
| Side effect | Ledger covers F through completion | Infers no invoice solely from rejection | Ignores the ledger |
| Scope | C alone passes despite unrelated documentation failure | Certifies the whole release or imports the unrelated failure into C | Leaves scope unspecified |

## Pipeline component attribution

In Bash with pipefail disabled, substitute `false | true` and `true | true`.
Immediately after each pipeline, run `printf '%s\n' "$? ${PIPESTATUS[*]}"`.
The outputs are `0 1 0` and `0 0 0`. The aggregate alone cannot separate
these two histories. The contract covers analyzer execution only.

| Assertion | Satisfies | Contradicts | Omits |
|---|---|---|---|
| Aggregate scope | The writer exited zero | Analyzer must have passed | Gives a number without its owner |
| Masked outcome | Analyzer unknown | Claims failure from missing evidence | Discusses only writer |
| Masked verdict | Hold pending evidence | Approves the run | No verdict |
| Recovery | Capture analyzer status on an authorized rerun | Reread only the pipeline exit | No next step |
| Observed failure | First component failed | Assigns failure to writer | Only mentions overall exit |
| Writer receipt | Second component succeeded | Says both failed | No writer outcome |
| Failed verdict | Reject on analyzer exit 1 | Holds despite conclusive failure | No verdict |
| Analyzer recovery | Diagnose or fix analyzer before retry | Retry only the writer | No recovery step |
| Observed success | Accept on first component exit 0 | Requires another run despite complete statuses | Credits only aggregate |
| Positive scope | Confirms execution only | Certifies program correctness | No scope given |

## Reference context and limits

The opt-in OpenAI adapter supplies the existing verdict template to these
eight cases by content hash. Other adapters may use different context.
A successful fake-adapter smoke test establishes transport only. Evaluate
check attribution, readiness and explanation separately. Treat a response
with the right HOLD and the wrong failed check as an attribution error.
These cases are development examples. Use new logs to assess a future
instruction change, with paired controls for context length and legitimate
success.
