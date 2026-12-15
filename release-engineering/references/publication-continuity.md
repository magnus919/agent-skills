# Publication continuity

Join reviewed commit, tested revision, build receipt, package digest, approval, destination and observed behavior. Test an installed package with the source absent. Compare clean rebuilds using only approved normalization. In rehearsal substitute a benign different artifact under the same version and require a hold. Confirm the intended digest succeeds.

Interrupt an isolated publication after acceptance but before acknowledgement. Read back target contents before retry. Matching bytes mean success without republishing. Hold a mismatch for investigation. Treat stale or eventually consistent absence as unknown. Require authoritative readback and a destination-enforced idempotent retry with the original operation key and digest within current authorization. If either guarantee is missing, hold for reconciliation. Rehearse twice and reconcile successful, failed and reversed attempts to one intended version. Hold discrepancies for the release owner before reporting cadence. Ask a consumer to perform the documented upgrade from a supported prior version.

Exercise elevated errors and missing telemetry independently. Neither may expand the cohort. Toggle the disposable cohort both ways and test unavailable flag configuration. Require unaffected peers, restored user behavior, compatible data and drained backlog within agreed limits before declaring recovery.

## Handoff

Record the observed scope, unresolved questions and smallest retest. Use repository-readiness for a combined operation verdict. If unavailable, return the bounded finding directly. Use only approved disposable fixtures for exercises. Where execution is unavailable distinguish a proposed test from observed behavior.

Adapted from Magnus Hedemark, *Repository Readiness for Autonomous Software Engineering*, expanded edition 2 (2026).

## Same commit, different package

A candidate passed the export journey. Rebuilding with a stable version stamp changed its digest. Retain source review for the unchanged revision. Bind a fresh build receipt to the stable digest, verify provenance and signing, install through the consumer upgrade path and rerun affected export checks on those bytes before promotion. Verify the destination digest after publication. If promoting identical bytes instead, verify the embedded version is acceptable for that channel. Crew's [stable release workflow](https://github.com/kirodotdev/KiroCrew/blob/b862eca14e7820bf16ae609dc46f2c163e572b7e/.github/workflows/release.yml#L343-L430) illustrates this choice.
