# Verify behavior against a live reference system

Use this when an incumbent establishes compatibility expectations and examples alone leave important behavior unchecked. A reference can change during a migration and can share defects with its replacement. State which requirements call for parity and which need an independent specification, property, or effect check.

## Define the comparison

- Bind the criterion to the exact candidate, incumbent, comparator and relevant configuration or dependency versions. For a moving incumbent, record the paired revisions for each observation and reverify the affected scope after changes.
- Specify required paths, cohorts and checkpoints, the observation window or coverage floor, and the acceptable differences before interpreting results. Record approved behavior changes and known defects. Review each material exclusion, tolerance or normalization against a realistic wrong result it might conceal.
- Run a known-match control and a near miss that must fail at the intended checkpoint. Confirm both paths reached the intended builds and state. A harness or pairing error leaves the affected criterion HOLD.
- For nondeterministic dependencies, use the same captured output on both paths where feasible. Compare the requests or other inputs to that dependency separately. Compare relevant output handling against the same result. When the variable output itself is the requirement, apply an appropriate property or statistical criterion.
- Verify isolation or single application of state changes at the effect boundary. Discarding a shadow response alone leaves writes, billing, messages, and other effects unchecked. Keep comparison data within approved access and retention boundaries.

## Use evidence at the scope it covers

Local fixtures make it cheap to diagnose a mismatch. Preserve the smallest safe reproducer and run it against the relevant baseline and exact candidate. If acceptance requires production-like or shadow evidence, verify the same behavior across comparable cohorts under the required configuration. Record eligible, compared, matched, mismatched, skipped, and errored counts, with denominators and reasons for exclusions. Define mutually exclusive outcomes so a comparison error cannot disappear into the match rate.

Localize divergence to the first relevant checkpoint. Use approved diagnostic metadata, such as a field or step name and a size difference, when raw inputs are sensitive. Group recurring mismatches for triage. Recheck downstream checkpoints after fixing an early divergence, since it may have concealed later ones. Confirm that a disappearing mismatch had a real opportunity to recur in the new build’s eligible cohort.

Issue PASS for criteria with sufficient evidence in their declared scope. Use FAIL when valid evidence demonstrates an unapproved divergence or a broken invariant. Use HOLD when required coverage, comparability, mechanism evidence, or evidence about side effects is missing. Record these in the [verdict template](verdict-template.md) and route cutover or rollback decisions to the project’s [migration](../../migration-engineering/SKILL.md) and [release](../../release-engineering/SKILL.md) policies.

When a missed defect or rejected workaround exposes a gap, record why the prior check passed. Add a test that detects the missed behavior, strengthen the comparator, or document an approved scoped exception. Requalify changed checks and supersede affected verdicts.

## Worked example

A streaming API rewrite must preserve the inputs sent to an upstream service, the response stream, and exactly one billing entry per eligible request. The incumbent still serves the user. Both paths consume the same recorded upstream result. The required streaming cohorts include ordinary requests and reconnects.

| Observation | Verdict supported |
| --- | --- |
| The candidate strips a meaningful newline from the upstream request. Both final bodies agree because both paths use the same upstream result. | FAIL for upstream input parity. The body comparison supports agreement on the compared bodies. |
| The billing ledger records one entry per paired request in the exercised ordinary cohort. | PASS for the billing requirement in that cohort, assuming the ledger check covers the relevant effects. |
| The comparison contains no eligible reconnect pairs. | HOLD for reconnect behavior. Matching bodies from ordinary requests provide no reconnect evidence. |

The repaired candidate restores the newline. Add a fixture that would fail if the upstream request were altered even when replay produces the same response. Requalify the comparator and check the repaired build against the named reference on the required ordinary and reconnect cohorts. The overall decision still includes all required criteria, including any stream-event and billing checks that the body comparison does not cover.

Anthropic’s Messages API migration provides the production precedent for calling a nondeterministic dependency once, comparing checkpoints on both sides of the call, and confirming sandbox fixes on comparable slices of live shadow traffic. GitHub’s Scientist documents prior use of an incumbent as a reference and the danger of shared effects. [Anthropic’s migration write-up](https://www.anthropic.com/research/migrating-api-to-rust), [GitHub’s Scientist case study](https://github.blog/developer-skills/application-development/scientist/)
