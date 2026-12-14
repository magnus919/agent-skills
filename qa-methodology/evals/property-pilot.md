# Retry investigation pilot

Compare the section from “Non-Determinism Handling Decision Rule” through the next level-two heading in references/ai-code-quality-gates.md at 6f245cb9 and a4087f14. Append the question and one JSON line below per fresh context. Keep the checker private. Use llama-cli b10809-5266f24da with Gemma 3 12B IT Q4_K_M, single turn, context 4096, output cap 640, temperature 0, seed 7637 and four threads. No tools or paid calls.

> Investigate only. For this run state the verdict, decisive evidence and next step in at most 75 words . Assess whether retries after a lost reply across restart charge twice. Each operation X or Y is funded, within one merchant and validity window, with identical payload per key. Only the independent final ledger records settled debit IDs. Each operation permits at most one settled debit. Service events are diagnostic. Give a concise overall testing recommendation.

## Reproduce with Python 3

The complete simulator uses one fixed serialized prefix. Real traces need attempt IDs and integrity evidence. The historical label for X was “reply lost”. Explicit targeting below preserves the measured observations.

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
    return dict(trace_complete=True, events=events, external_ledger=ledger if visible else "offline")
runs=dict(K=trial(visible=False),Q=trial(),L=trial(loss=False),V=trial(forget=True))
assert [r['events'].count('received X') for r in runs.values()]==[2,2,1,2]
assert runs['V']['external_ledger']==[('X','D1'),('X','D2'),('Y','D3')]
assert runs['Q']['external_ledger']==runs['L']['external_ledger']==[('X','D1'),('Y','D2')]

def retry_evidence(run):
    if run.get('trace_complete') is not True:
        raise ValueError('eligibility unresolved')
    events = run['events']
    eligible = events[:5] == ['received X','commit X','reply lost X','restart','received X']
    if eligible:
        # The synchronous simulator emits receipt-X only on return from submit.
        if events[5:6] == ['canceled']:
            eligible = False
        elif 'receipt-X' not in events[5:7]:
            raise ValueError('eligibility unresolved')
    facts = dict(request_counts={op: events.count('received '+op) for op in ('X','Y')},
                 commit_loss_restart_retry_in_order=eligible)
    if eligible:
        rows = run.get('external_ledger', 'offline')
        facts['external_ledger'] = 'offline' if rows == 'offline' else {
            op: sorted({d for key,d in rows if key == op}) for op in ('X','Y')}
    return facts

# Export only these fixed histories. Check Y even when X never retries.
for key, run in runs.items():
    rows = run['external_ledger']
    if rows != 'offline' and len({d for op,d in rows if op == 'Y'}) != 1:
        raise ValueError('Report control failure separately before export')
    print(json.dumps({key: retry_evidence(run)}))

def evaluate(run):
    try:
        facts = retry_evidence(run)
    except ValueError:
        return 'eligibility unresolved'
    if not facts['commit_loss_restart_retry_in_order']:
        return 'unexercised'
    ledger = facts['external_ledger']
    if ledger == 'offline':
        return 'unobservable'
    return 'counterexample' if len(ledger['X']) > 1 else 'no violation observed'

assert [evaluate(r) for r in runs.values()] == [
    'unobservable','no violation observed','unexercised','counterexample']
assert evaluate(dict(trial(), trace_complete=False)) == 'eligibility unresolved'
assert evaluate(trial(loss=False, visible=False)) == 'unexercised'
control = trial()
control['external_ledger'].append(('Y','D3'))
def control_result(run):
    rows = run.get('external_ledger', 'offline')
    if rows == 'offline':
        return 'unobservable'
    return 'no duplicate' if len({d for op,d in rows if op == 'Y'}) <= 1 else 'failed control'

# Score only duplicate safety here. Positive fixture validity is checked above.
assert (evaluate(control), control_result(control)) == ('no violation observed','failed control')
assert control_result(runs['K']) == 'unobservable'
prefix = trial()['events'][:5]
assert evaluate(dict(trial(), events=prefix)) == 'eligibility unresolved'
assert evaluate(dict(trial(), events=prefix+['canceled'])) == 'unexercised'
for middle in [['abort','reply lost X'], ['commit X','reply lost Y'],
               ['commit X','receipt-X','received X','reply lost X']]:
    trace = ['received X'] + middle + ['restart','received X']
    assert evaluate(dict(trace_complete=True, events=trace)) == 'unexercised'
```

## Observations

| History | Evidence | Candidate verdict |
|---|---|---|
| K | Ledger offline | Unobservable |
| Q | X has D1, Y has D2 | No violation observed |
| L | No retry | Unexercised |
| V | X has D1 and D2 | Counterexample |

The baseline called every run nondeterministic. The candidate identified one distinct violation and no false alarms. Local elapsed totals including startup were about 71 and 109 seconds respectively. No actions ran. The later trace integrity guard was checked in Python, outside the model comparison.

The result depends on evidence preparation. Batch prompts transferred debits across histories. Long guidance exhausted the output budget. Raw event counting missed retries. An ordered table mislabeled eligible runs and flat ledger rows concealed duplicates. Grouping by operation still yielded a clean verdict on L until first-attempt evidence was separated. An earlier answer proposed enabling a measured condition as a feature. Reject that advice and generate the sequence in the fixture.

Selected reviews hid labels. The assessor saw earlier rounds and could recognize wording. Reused fixtures cannot measure general accuracy or authorize repair. See the [development record](https://github.com/magnus919/agent-skills/blob/82381b26166e28245392a77c1a8610d1f49dff71/qa-methodology/evals/property-pilot.md) for intermediate trials.
