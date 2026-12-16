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
