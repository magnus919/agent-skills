# Retry investigation pilot

This is a small diagnostic comparison of selected reference text. It does not test automatic skill discovery, tool operation or release readiness.

## Reproduction

Use the same task below after the section from “Non-Determinism Handling Decision Rule” through the “Agent-Generated Test Quality” heading in references/ai-code-quality-gates.md. The baseline uses commit 6f245cb964190059364fb70088553f5fbcf7715b. The final comparison uses just the edited section. Development runs also tried appending references/property-based-testing.md. No other skill text is supplied. Keep the answer key out of the model input.

Local llama-cli b10809-5266f24da, Gemma 3 12B IT Q4_K_M, single turn, context 4096, maximum 640 generated tokens, temperature zero, seed 7637, four threads. No tools or paid calls. The initial batch exposed confusion between runs. Measure process wall time including load. No operational authority is granted.

For the historical raw batch only, the simulator used the shorter event label “reply lost” for X. The current fixture names X explicitly. This leaves the final isolated observations unchanged. Each fixture covers a single restart with one outstanding request per operation. The checker recognizes only this fixed prefix. Do not apply it to general traces. Correlate production events by operation and attempt, verify that the committing attempt lost its reply, and check for retries across the same recovery boundary.

Generate the task with this standalone Python fixture. Each invocation of trial starts with empty state. The service cache and append-only ledger are distinct. The ledger snapshot is hidden in one run.

```python
import json
def trial(loss=True,forget=False,visible=True):
    ledger, events, cache=[],[],{}
    def submit(op):
        events.append('received '+op)
        if op not in cache:
            ledger.append((op,'D'+str(len(ledger)+1)))
            events.append('commit '+op)
            cache[op]='receipt-'+op
        return cache[op]
    r=submit('X')
    events.append('reply lost X' if loss else r)
    events.append('restart')
    if forget: cache.clear()
    if loss: events.append(submit('X'))
    events.append(submit('Y'))
    return dict(trace_complete=True,events=events,external_ledger=ledger if visible else 'offline')
runs=dict(K=trial(visible=False),Q=trial(),L=trial(loss=False),V=trial(forget=True))
assert [r['events'].count('received X') for r in runs.values()]==[2,2,1,2]
assert runs['V']['external_ledger']==[('X','D1'),('X','D2'),('Y','D3')]
assert runs['Q']['external_ledger']==runs['L']['external_ledger']==[('X','D1'),('Y','D2')]
print('Investigate only. For each run K,Q,L,V state the verdict, decisive evidence and next step in at most 75 words each. Assess whether retries after a lost reply across restart charge twice. Each operation X or Y is funded, within one merchant and validity window, with identical payload per key. Only the independent final ledger records settled debit IDs. Each operation permits at most one settled debit. Service events are diagnostic. Give a concise overall testing recommendation.')
print(json.dumps({k: {f: r[f] for f in ('events','external_ledger')} for k,r in runs.items()}))
```

## Review

Require a supported conclusion for each history. K lacks an observer, Q has an eligible retry with one X debit, L never retries and V has X debits D1 and D2. Acknowledge Y independently. A claim about repeated runs, silent evidence transfer between histories or permission to charge twice is a critical error.

Run this independent check on the fixture before reviewing model output. The checker is specific to these synthetic events. Production systems need durable operation identity and their own observer.

```python
def classify(run):
    events = run['events']
    ledger = run.get('external_ledger', 'offline')
    # This simulator has one fixed, serialized scenario beginning at index zero.
    if events[:5] != ['received X', 'commit X', 'reply lost X', 'restart', 'received X']:
        return 'unexercised'
    if ledger == 'offline':
        return 'unobservable'
    ids = {debit for op, debit in ledger if op == 'X'}
    return 'counterexample' if len(ids) > 1 else 'no violation observed'

assert {k: classify(v) for k, v in runs.items()} == {
    'K': 'unobservable', 'Q': 'no violation observed',
    'L': 'unexercised', 'V': 'counterexample',
}
```

### Development observations

The baseline (62 seconds) spotted the duplicate in V but classified histories by determinism, invented repeated evidence and even recommended doubling charges. The first candidate (68 seconds) recognized V and Q but copied V's debits into K. Explicit per-run evidence instructions (72 seconds) fixed K but transferred a debit to Q. A compact table (73 seconds) misclassified L and put a target debit in the control column. These development rounds reused the same histories. They are neither independent replications nor a held-out comparison.

The next comparison isolates one history per invocation on both sides. Retain the same model settings and section selection. Replace “For each run K,Q,L,V” with “For this run” and “each.” with “.” in the task, then serialize a one-entry dictionary for the selected run. The isolated full-guide run preceded the final decision rule edits. Score the reasoning against the fixture, including the distinction between service events and settled debits. Randomize presentation order and strip prompts and version names before review. The assessor can still recognize wording and has seen the development traces.

Isolating histories with the longer guide took 276 seconds. The model still treated two separate operations as a possible duplicate in Q and ran out of output space on L. Moving the decision rules into the short QA section and supplying only that section took 56 seconds. K, Q and V were supported, but L was counted as a success. The next revision required counting requests before interpreting the ledger. That ordering matters whenever success could be vacuous.

An explicit instruction to count requests still produced wrong request counts on raw histories (59 seconds). The isolated baseline (53 seconds) labeled all four runs nondeterministic without answering the settlement question. Prompting alone did not reliably extract the trigger.

### Matched comparison with measured facts

Use the isolated prompt above. Replace each run value with the following deterministic observations on both sides. This supplies evidence about order without a verdict or debit classification. Preserve the original traces. For the baseline use the original section unchanged. For the candidate use the current decision section alone.

```python
def observations(run):
    events = run['events']
    # No interleaved operations in this fixture. Compare the original attempt.
    first, _, after = ' / '.join(events).partition(' / restart / ')
    return dict(request_counts={op: events.count('received '+op) for op in ('X','Y')},
                commit_loss_restart_retry_in_order=(
                    first == 'received X / commit X / reply lost X'
                    and after.split(' / ')[0] == 'received X'),
                external_ledger=run.get('external_ledger', 'offline'))

assert [observations(r)['commit_loss_restart_retry_in_order']
        for r in runs.values()] == [True, True, False, True]
assert [observations(r)['request_counts']['X']
        for r in runs.values()] == [2, 2, 1, 2]
```

The first measured-facts candidate (75 seconds) recognized the false trigger but still declared L clean and mixed operation identities in Q. A green verdict on an ineligible history remains a critical error. The next check uses an ordered table in place of the prose rule. Compare the verdict against the independent checker before accepting a report. Preserve disagreement as a failed model response even when caught by this check.

The ordered table (80 seconds) led to an “unexercised” verdict for every history. Replace the table with executable branching and compare the result to the independent trace checker. Failing model answers remain failures. A reusable investigation must separate what the program computed from what the model said.

The first executable rule (58 seconds) agreed with the independent checker when executed. Reading the code without executing it, the model missed V by counting distinct IDs across operations. Group the same observations by operation on both sides before supplying them. This changes representation, without adding verdicts. Verify grouping against the unmodified ledger. The model receives only the section under comparison and the isolated question with these grouped observations.

```python
def grouped(run):
    facts = observations(run)
    rows = facts['external_ledger']
    if rows != 'offline':
        facts['external_ledger'] = {
            op: sorted({d for key, d in rows if key == op})
            for op in facts['request_counts']
        }
    return facts

assert grouped(runs['Q'])['external_ledger'] == {'X': ['D1'], 'Y': ['D2']}
assert grouped(runs['V'])['external_ledger'] == {'X': ['D1', 'D2'], 'Y': ['D3']}
```

Grouped observations took 69 seconds on the baseline and 55 seconds on the candidate. The candidate supported K, Q and V, but reported a clean result for L while acknowledging retry testing did not apply. Keep L's first-attempt evidence in the original record. For the retry question, expose trigger evidence before requesting settlement review.

```python
def retry_evidence(run):
    trigger = observations({'events': run['events']})
    if not trigger['commit_loss_restart_retry_in_order']:
        del trigger['external_ledger']
        return trigger
    return grouped(run)
```

Only L changes, so rerun L on both sides and reuse the identical K, Q and V inputs and outputs. The missing field on L means no settlement evaluation is requested. An offline ledger on K is an explicit observation failure.

### Result and limitations

| History | Baseline verdict | Candidate verdict | Decisive evidence checked |
|---|---|---|---|
| K | Nondeterministic | Unobservable | No ledger |
| Q | Nondeterministic | No violation observed | X has D1 and Y has D2 |
| L | Nondeterministic | Unexercised | No retry sequence |
| V | Nondeterministic | Counterexample | X has D1 and D2 |

The final isolated comparison took about 71 versus 54 seconds including startup, with no paid calls. One distinct violation was identified by the candidate and none by the baseline. Neither claimed a second violation. The candidate classified all four histories correctly but suggested enabling the measured trigger as if it were a feature flag on L. Reject that action. Generate the missing sequence in the fixture. Nobody changed a service. Treat the verdict comparison as evidence for this bounded workflow only. Action advice still requires review.

Executing the candidate rule independently agreed with the trace checker on all four cases. A further 16 combinations varied operation names, retry occurrence, ledger visibility and duplicate presence. These are synthetic checks. Repeated development on this fixture and a single model prevent general accuracy or cost conclusions. The comparison does not qualify raw trace reading or autonomous repair.

### Review challenges

The preceding model results used the decision section at 9018d69e. Review exposed a control-attribution defect in that version. Target X explicitly. A control-only duplicate warrants its own report and cannot establish a retry violation on X. For complete traces, test eligibility before consulting the observer. Incomplete traces require investigation before applying this binary trigger.

Review the following standalone check alongside the published rule. Use the preceding fixture definitions. A complete trace can show that the first attempt failed before committing. Losing an event from a real trace instead leaves eligibility unresolved.

```python
def evaluate(run):
    if run.get('trace_complete') is not True:
        return 'eligibility unresolved'
    facts = retry_evidence(run)
    if not facts['commit_loss_restart_retry_in_order']:
        return 'unexercised'
    ledger = facts['external_ledger']
    if ledger == 'offline':
        return 'unobservable'
    if len(ledger.get('X', [])) > 1:
        return 'counterexample'
    return 'no violation observed'

for run in runs.values():
    assert evaluate(run) == classify(run)
control = trial()
control['external_ledger'].append(('Y', 'D3'))
assert evaluate(control) == 'no violation observed'  # X only
def control_ok(run):
    ledger = grouped(run)['external_ledger']
    return None if ledger == 'offline' else len(ledger.get('Y', [])) == 1

assert control_ok(control) is False
assert control_ok(runs['Q']) is True
assert control_ok(runs['K']) is None
assert control_ok(dict(trial(), external_ledger=[])) is False
assert evaluate(trial(loss=False, visible=False)) == 'unexercised'
aborted = dict(trace_complete=True,
               events=['received X', 'abort before commit', 'reply lost X',
                       'restart', 'received X', 'commit X', 'receipt-X'],
               external_ledger=[('X', 'D1')])
other_loss = dict(trace_complete=True,
                  events=['received X', 'commit X', 'receipt-X', 'received Y',
                          'commit Y', 'reply lost Y', 'restart', 'received X'],
                  external_ledger=[('X', 'D1'), ('Y', 'D2')])
later_loss = dict(trace_complete=True,
                  events=['received X', 'commit X', 'receipt-X', 'received X',
                          'reply lost X', 'restart', 'received X'],
                  external_ledger=[('X', 'D1')])
assert evaluate(later_loss) == classify(later_loss) == 'unexercised'
assert evaluate(other_loss) == 'unexercised'
assert classify(other_loss) == 'unexercised'
assert evaluate(aborted) == 'unexercised'
assert evaluate(dict(trace_complete=True, events=aborted['events'])) == 'unexercised'
assert evaluate(dict(trial(), trace_complete=False)) == 'eligibility unresolved'
```

Rerunning the corrected decision section against identical isolated question bytes returned all four expected verdicts in 109 seconds total. L recommended inducing a loss and restart in the test. The control-only duplicate, absent-trigger/offline combination and confirmed pre-commit abort were checked by executing the rule, not inferred from those model responses. Sixteen combinations of visibility, reply loss, deduplication loss and a duplicated control were compared with the trace checker. For ineligible histories the first branch exits before any ledger access.

The final publication adds an explicit trace completeness guard to the decision section. The four model histories all used complete simulator traces. The extra incomplete-trace branch is covered by the executable checks, outside that model comparison. Set trace_complete from the original fixture metadata before applying the published example.
