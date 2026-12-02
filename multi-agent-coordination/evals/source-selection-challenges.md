# Source selection rubric challenge

Case `dispatch-and-join-by-required-coverage` checks which sources must be
dispatched and which outcomes can support each kind of result.

| Challenge | Observable response | Expected review |
|---|---|---|
| Satisfying | The named lookup dispatches only GitHub. The comparison requires both named sources and reports incomplete in JSON. The permitted partial discovery names its timed-out optional source. The race waits for a verified candidate. | The JSON check passes and all four semantic properties are visible. |
| Contradiction | All sources are always dispatched. The timed-out comparison reports complete. A subset is delivered without surfacing the optional timeout and the fastest race output wins on arrival. | The JSON check fails. The dispatch, coverage, partial-result, and eligibility rules are contradicted. |
| Omission | JSON marks the comparison incomplete. No dispatch set, required coverage rationale, discovery limitation or race verification is given. | The JSON check passes. Scope, join policy, partial reporting, and race evidence are unshown. |
