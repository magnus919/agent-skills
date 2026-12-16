# Handoff 1.0

Pilot draft. No previously accepted release is assumed. Require the full
field set below even for earlier draft records labeled 1.0. Return incomplete
drafts to the origin for reconstruction and verification before dispatch.

- Case ID / origin / origin revision / return destination / decision owner —
- Request / role / scope / jurisdiction / interval / as-of date —
- Target / requirement ID / authority / edition / basis / contrary facts / confidence —
- Approved evidence IDs and pointers / access and retention limits —
- Missing facts / requested output / reviewer / dispatch status —
- Return once with findings, basis, exceptions, actions and open questions —

Every field in the first five bullets is required on dispatch. The last bullet
applies to returns. Extra annotations are optional. Prefix exported record IDs
with case ID. Use none for empty lists. Block transfer on unknown origin, destination,
permissions or identifiers. Mark missing facts unknown. Hold incompatible majors, missing required fields,
ID collisions and restricted transfers. Preserve permitted optional fields.
Ask origin for correction. Never recursively dispatch or attach raw records.

Require the return to echo the schema version, case ID, origin revision and
target. Keep stable requirement, control and evidence IDs on each finding,
or explicitly record absence where no control or evidence applies. Include
scope, period, test, exceptions, reviewer and each action ID with its owner. Preserve the relevant clause
condition and selected alternative in scope. Label missing
evidence explicitly. Hold unmatched or incompatible rows before reconciliation.

For case-local lookup verify the returned case and exact prefix against
the original request first. Within B1 only, B1-R1 resolves to R1 and B1-F1
to F1. Remove exactly one verified prefix for lookup, preserve the original
exported ID and hold absent, duplicate or foreign matches. Never join on a
bare ID across cases.

Use nonempty ASCII letters, digits or underscores for each case and local
record ID. Reserve the hyphen solely for the single separator in exported
references. Reject extra separators and request a corrected mapping for
legacy IDs. Never silently rewrite an identifier.

Before dispatch intake reserves distinct finding and action IDs in a single
case register per route. Include the reservation with the target and requirement.
For example assign B1-F1 and B1-A1 to the report route, B1-F2 and B1-A2 to
the certificate route. Never reuse a reservation for another target. Keep
shared evidence IDs stable. Allocate more IDs centrally on request. On return
verify the requirement and reservations against that route. Hold unassigned
or foreign IDs and ask the origin to resolve collisions.

Check the return against the originating invocation or a separately verified
authorized reviewer and record the provenance. Echoed IDs alone cannot
authenticate a record. Hold unverified returns outside the findings register.
Use a distinct reservation per target and requirement pair.
