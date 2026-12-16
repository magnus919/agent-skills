# Handoff compatibility

Version 1.0 uses the [example](templates/handoff.md) as a two-route illustration.
Require shared fields once and one route record per requested target. Omit
unrequested routes entirely. A no-match intake needs no dispatch. Distinguish
an unrequested target from a requested target with unknown scope.
Use explicit unknowns for absent facts. Include case ID and originating revision.
A minor revision may add optional fields. Preserve unfamiliar fields verbatim
on return unless access restrictions forbid transfer. Never ignore a restriction.
Changed meanings or required fields need a new major version.

Check version, required fields, IDs, permissions and destination before use.
For missing versions, incompatible majors, conflicting IDs or inaccessible
pointers, preserve the original locally and request a corrected handoff.
Do not silently downgrade or claim the affected assessment ran.

A named job may start directly. Dispatch only to installed relevant targets.
Return once to the originating owner with findings, basis, exceptions, gaps,
reviewers and actions. Never recursively redispatch. If absent, name the missing
capability and return pending questions and an owner without an assessment.

Test direct installs, router alone, router plus either specialist, both together,
an extra optional field, absent version and incompatible major. Record client,
selector, exact revision, observed destination and lost fields. On regression
restore the last verified package and routes, repeat the same matrix and retain
both results. No migration of stored records in place.

## Required 1.0 fields

Require version, case ID, origin and revision, return destination, decision
owner, request, role, scope, jurisdiction, as-of date and access and retention
limits once. For each requested route require target selector, requirement ID,
authority and edition, interval, basis, contrary facts, confidence, evidence
IDs and approved pointers, missing facts, requested output, reviewer and
dispatch status. Extra annotations are optional. Use explicit unknowns for
facts under investigation and none for empty lists. Never invent identifiers.
Unknown target, origin, destination or permissions blocks transmission.

Prefix exported IDs with the case ID. On return echo version, case ID, origin
revision and target. Require the exact dispatched requirement ID on every finding. Only
control and evidence references can be explicitly absent where inapplicable.
Also require finding ID, scope, period, basis, method, exceptions,
reviewer, actions with IDs and owners, and open questions.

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
