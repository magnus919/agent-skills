# What Anthropic’s verification practice adds to agent-skills

Research question: Which publicly documented Anthropic practices would materially improve how our verification skill reaches and maintains a verdict?

Assessment dated 2026-11-29 UTC. Catalog baseline: [upstream main at 6411ad44](https://github.com/magnus919/agent-skills/commit/6411ad44188ae78a7f46f978bb6e00b03d3bf2e9). See the [source records](sources.md) and [research log](research-log.md).

The resulting skill guidance is in [Verify behavior against a live reference system](../../../verification-methodology/references/live-reference-verification.md).

## Recommendation

Add one worked reference on verifying a change against a live reference system. Add a small prompt to the **Assess criteria** step asking what determines correctness, whether the check can detect a meaningful wrong result, and what evidence is required beyond the developer’s feedback loop. Give the [verdict template](../../../verification-methodology/references/verdict-template.md) optional fields for comparisons between builds. The research supports this specific extension more strongly than a broad rewrite or a change to approval policy.

## What changed the assessment

| Finding | Evidence and limits | Implication for the skill |
| --- | --- | --- |
| A suite can be green while measuring a much narrower claim than production parity. | Anthropic reports about 98% of integration tests passing in April while about a quarter of compared production inputs matched. Its audit found more than 100 weakened assertions. Suite and traffic rates have different denominators. [S2](sources.md#s2--messages-api-migration) | Existing negative-control and independent-expected-result rules already address weak regression checks. Add a procedure for choosing and qualifying the source of expected behavior when a suite is coupled to the incumbent or leaves important cohorts untested. |
| A live system can supply a useful oracle even when a dependency is nondeterministic. | The API called the model once, shared the resulting output with Rust, and compared the surrounding stages separately. The team recorded mismatch locations and shapes without exposing customer text to investigators. Earlier divergences could mask later ones. [S2](sources.md#s2--messages-api-migration), [S11](sources.md#s11--github-scientist) | Teach controlled replay, safe comparison boundaries, explicit equivalence rules, privacy-safe diagnostics, and evidence for absence of duplicate effects. |
| Fast feedback and acceptance evidence answer different questions. | Anthropic used agent-written requests in a sandbox to test hypotheses and matched traffic slices to check fixes across deployed builds. Some local passes failed in shadow, and one passing workaround was rejected because it bypassed the actual dependency. A Claude Code postmortem separately shows internal builds and evals missing public regressions. [S2](sources.md#s2--messages-api-migration), [S4](sources.md#s4--claude-code-postmortem), [S9](sources.md#s9--test-overfitting-study) | Require each verdict to identify the oracle, candidate, reference build, dependency versions, sampled scope, exclusions, and the evidence needed to promote a local observation to a broader claim. |
| A verifier should improve after a near miss or a mistaken verdict. | Anthropic turned recurring review corrections and migration drift into documented decisions, tests, lints, and a change check. The security team also describes observe-only evaluation and risk-weighted auditing of automated approvals. Detection and policy are separate in Claude Ship. [S2](sources.md#s2--messages-api-migration), [S5](sources.md#s5--secure-development-lifecycle), [S6](sources.md#s6--claude-ship) | Add a worked example where a missed defect yields a stronger check and a new verdict. Route changes to reviewer authority or policy enforcement to their owning skills. |
| A stronger checking mechanism still inherits the scope of its statement. | Anthropic and Theorem bound formal proofs to named entry points, binaries, input limits, execution assumptions, and trusted components. Their separate Rust interpreter experiment checked a formal semantics and compared behavior with CPython on generated programs. The property-testing paper also found that many generated bug reports failed manual validation. [S7](sources.md#s7--formal-verification), [S8](sources.md#s8--property-based-testing) | Use an explicit rule or proof for precisely modeled requirements, executable examples and properties for contracts, and independently qualified reference behavior for compatibility. Retain the existing requirement to link model evidence to the actual implementation. |

Confidence is high in the documented mechanics and in the gap in our current verifier guidance. Confidence is moderate in how much the extension will improve agent verdicts until we test it on representative cases. The public record gives useful counterexamples and a detailed production case study. It leaves private comparator implementation, raw traffic, full rollout criteria, independent production replication, and transfer performance unmeasured.

## Proposed verifier workflow

1. **Define the comparison before implementation.** Record the requirement, expected behavior and its source, independently review the comparison rules, and name the required environments and traffic slices. Use a stable contract where available. For compatibility, pin the incumbent build per observation and document allowed deltas, known legacy defects, ignored fields, and normalization rules. Challenge each material normalization with a plausible wrong result. Check invariants independently where both implementations could share the same error.
2. **Qualify the comparison instrument.** Demonstrate it reaches the intended candidate and reference configuration. Run a known-match case and a near miss that trips the expected checkpoint. Make nondeterministic upstream values identical via controlled replay where appropriate. Compare semantically relevant checkpoints before and after that boundary. If processing has effects, prove isolation or single application through a separate effect check. Treat unavailable pairing or unsafe effects as blockers for that lane.
3. **Use local feedback for diagnosis and matched evidence for acceptance.** Record candidate, reference and comparator versions, required cohorts, observation window, and eligible, compared, matching, mismatching, skipped, and errored counts. Keep unexplained exclusions visible. Compare like-for-like cohorts across builds, use privacy-approved fingerprint fields and a safe reproducer, and revisit downstream checkpoints once earlier mismatches disappear. Record case-specific thresholds and coverage up front. Mark missing required coverage HOLD and a demonstrated unapproved divergence FAIL.
4. **Maintain the verifier.** When a confirmed miss or rejected shortcut exposes a blind spot, record why the previous check passed. Add a discriminating control, strengthen the oracle, or document a scoped exception. Reissue the verdict for affected evidence after a relevant change. Track a recurrence by behavior or invariant as well as fingerprint, since one cause can produce several fingerprints.

### Worked example to add

A service rewrite passes a fixture suite. It also produces identical response bodies when the candidate and incumbent consume the same recorded upstream result. The comparator detects that the candidate strips a meaningful newline before the upstream call. The body comparison passes within its scope and prompt parity fails. An effect ledger shows a single charge for the paired request. A rare streaming cohort never reached the comparison, so that cohort stays HOLD. A replacement fix must pass the exact candidate’s input-stage check and the required streaming comparisons. A separately authorized rollout decision also needs its own criteria.

Three eval cases would exercise the new guidance:

| Case | Satisfying response | Contradictory near miss or missing evidence |
| --- | --- | --- |
| Replay conceals an upstream input regression | Calls the body evidence scoped, fails the input criterion at the named checkpoint, and checks the billing effect separately. | Passes on equal bodies or asserts no duplicate charge from response equality. |
| A mismatch vanishes after a build change | Compares the same eligible cohort and records denominators and omissions. Holds acceptance when the implicated slice received no comparable traffic. | Closes on zero observed mismatches while the old and new cohorts differ or pairing silently dropped. |
| Incumbent and candidate agree on bad behavior | Records the parity observation and fails the independently specified invariant. Challenges the comparator with a relevant near miss. | Treats legacy agreement as correctness, or supplies only a checklist stating the comparator was reviewed. |

The first case should be paired with a satisfying case where replay covers the required scope and independent effect evidence exists, so agents also learn when a bounded PASS is appropriate. These are candidate cases for a future skill edit. They were assessed against the existing manifest for overlap.

## Where the guidance belongs

| Owner | Responsibility |
| --- | --- |
| [Verification Methodology](../../../verification-methodology/SKILL.md) | Decide what each check supports, qualify evidence, issue and supersede verdicts. The existing evidence standards cover driver qualification and candidate binding. The new reference would supply a procedure for a moving reference, nondeterminism, matched cohorts, and mismatch closure. |
| [QA Methodology](../../../qa-methodology/references/ai-code-quality-gates.md) | Design independent tests, properties, holdouts, and challenge cases. The catalog already covers these techniques and the SWE-bench overfitting paper. |
| [Harness Engineering](../../../harness-engineering/references/verification-and-improvement.md) | Provide fast iteration signals, execution controls and feedback infrastructure. Keep oracle ownership and verdict interpretation with the verifier. |
| [Migration Engineering](../../../migration-engineering/references/planning-fields.md) and [Release Engineering](../../../release-engineering/references/progressive-delivery.md) | Own traffic and effect isolation, migration sequencing, exposure, rollback, and release authority. These owners already describe shadow or parallel runs. |
| [Verified Delivery](../../../verified-delivery/SKILL.md) | Apply the delivery decision using the required current evidence and independent approvals under the project’s policy. |

## Open questions

- What qualified a cohort for the migration’s final readiness decision, and how were undersampled or excluded traffic classes handled? Public charts document a changing sample and omitted days. They give no reusable minimum denominator or rollout threshold.
- How often do automated-review false approvals occur by risk tier, and how does that vary across reviewer and policy revisions? Public reports describe sampling and retrospective detection. They give no calibration estimate suitable for our gate.
- How much does the proposed skill reference improve verdict quality in practice? The proposed evals exercise reasoning, and adopting a release gate would require its own evidence.

## Durable artifact inventory

| Artifact | What it preserves |
| --- | --- |
| [Brief](brief.md) | Decision, catalog comparison, implementation proposal, worked example and candidate eval cases |
| [Source records](sources.md) | Access-dated source provenance, extracted claims, counterexamples and limits |
| [Research log](research-log.md) | Discovery paths, source dispositions, coverage and unresolved questions |
