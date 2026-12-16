# SOC 2 preparation packet

- Case / revision / as-of date / buyer wording / decision owner / named CPA —
- Entity / report users / permitted purpose / distribution restrictions —
- Type / date or period / sites / boundaries / exclusions / changes / incidents —
- System narrative from input to output / people / processes / technology —
- Description and evaluation source IDs / locators / editions / rights / gaps —
- Opinion type and reliance limits / management assertion covering description,
  design and applicable operating period, unsigned —

| Requirement ID | Promise | Category and selection rationale | Dependency and treatment | User responsibility | Control and owner | Design and implementation |
|---|---|---|---|---|---|---|
| | | | | | | |

| Evidence ID and approved pointer | Provenance and integrity | Collected and covered dates | Population and selection basis | Access, redaction and retention |
|---|---|---|---|---|
| | | | | |

| Requirement and control IDs | Test ID and acceptance rule | Evidence IDs | Observation and exceptions | Contrary evidence | Status and reviewer |
|---|---|---|---|---|---|
| | | | | | |

| Finding ID, requirement ID, test ID and evidence IDs | Impact and priority | Action ID and CPA request or correction | Owner and due date basis | Retest and closure | Next review trigger |
|---|---|---|---|---|---|
| | | | | | |

Record supported items, denominator, unknowns and justified exclusions only
against a verified inventory. Return permitted metadata, never raw records.

## Optional routed return

For a routed request, echo handoff version 1.0, case ID, origin revision and
target. Prefix exported IDs with the case ID. Each finding must identify the exact
dispatched requirement ID. Hold the return if that ID is missing or ambiguous.
Only control or evidence references may be explicitly absent when inapplicable.
Include those references or absence, finding ID, scope, period, basis,
method, exceptions, reviewer, actions with IDs and owners, and open questions.
Keep the return unsent for preparation-only requests.

Use nonempty ASCII letters, digits or underscores for each case and local
record ID. Reserve the hyphen solely for the single separator in exported
references. Reject extra separators and request a corrected mapping for
legacy IDs. Never silently rewrite an identifier.

Use only the finding and action IDs reserved by intake for this route.
Never create new IDs independently in a shared case. If the reservation is
missing or exhausted, request more IDs from intake before reconciliation.
Preserve the original IDs on retest.
