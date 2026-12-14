# AI Code Quality Gates: QA Ownership in AI Factories

## Independent Verification Principle

**Separate development testing from independent acceptance certification.** Implementers should test and debug their own changes; their self-report alone cannot certify acceptance.

This is the structural foundation of quality in agentic workflows. Evidence: IBM Research (Ahmed et al., 2025, arXiv:2511.16858) measured LLM-based automated program repair on SWE-bench Verified and found test overfitting rates of **21.8% (Claude-3.7-Sonnet) to 35.9% (GPT-4o)** — patches that pass white-box tests but fail held-out black-box tests. Critically, test-based refinement *increases* overfitting (21.8% → 25.5% for Claude; 33.0% → 35.9% for GPT-4o), because exposing tests to the generating model creates a feedback loop that games the oracle rather than fixing the code.

### Independence in Agentic Workflows

For acceptance review, use a separate evaluator context without the maker's persuasive narrative or private assumptions. Supply the accepted contract, candidate and direct evidence. Session separation is one control; it does not guarantee uncorrelated errors or a correct oracle.

> **WARNING — Same-session self-review is NOT independent.** An agent that implements code in one turn and reviews it in the next turn of the SAME session shares priors, blind spots, and confirmation bias within that context window. The reviewing turn has already "seen" the implementation rationale and will anchor on it. This is the agentic equivalent of a developer approving their own PR.

| Verification Model | Independence? | Why |
|-------------------|--------------|-----|
| Same agent, same session, next turn | NO | Shared context, shared priors, confirmation bias |
| Same model, fresh session, no memory | Context separation only | Can retain systematic model errors; verify against independent observations |
| Different model, fresh session | Context/model separation | May reduce shared errors; diversity does not guarantee correctness |
| Human reviewer | Separate reviewer | Can still share assumptions; inspect the oracle and evidence |

## QA-Owned Artifacts per Gate

Pipeline phases and gate verdict formats belong to [spec-driven-development](../../spec-driven-development/SKILL.md). QA owns the **verification layer** at each gate:

| Gate | QA-Owned Artifact | What QA Does |
|------|------------------|--------------|
| **Gate 1** (spec review) | Spec testability review | Run [../scripts/check-ac-testability.py](../scripts/check-ac-testability.py) to flag untestable ACs; verify every AC has an observable outcome and verification method |
| **Gate 2** (plan review) | Verification plan | Produce the plan artifact mapping every AC to a verification method, verifier, and evidence format |
| **Gate 3** (implementation review) | Independent verification | Execute the verification plan in a SEPARATE agent session; record pass/fail per AC with evidence |
| **Gate 4** (acceptance) | Verdict with evidence dossier | QA issues the final verdict: every AC verified, NFR evidence attached, no AC unmapped |
| **Post-merge** | Canary observation plan | Define AC-tied success metrics and rollback triggers for progressive rollout |

### Verification Plan Structure

Use [templates/verification-plan.md](../templates/verification-plan.md) as the fillable artifact when producing a verification plan. The plan must contain:

1. **AC→verification-method traceability matrix** — every acceptance criterion maps to one of: test, inspection, analysis, or demonstration. No AC may be unmapped.
2. **Verifier assignment** — who/what performs each verification (independent agent session, human, automated script).
3. **Evidence format** — what artifact proves the verification (test output log, screenshot, metrics snapshot).
4. **NFR verification approach** — how non-functional requirements (latency, throughput, security) are measured.
5. **Exit criteria** — the observable state that means "verification complete" (e.g., 100% AC coverage, zero critical findings, NFR thresholds met).

### Non-Determinism Handling Decision Rule

AI-generated code often exhibits non-deterministic behavior (LLM outputs, randomized algorithms, concurrency).

| Condition | Verification Approach |
|-----------|----------------------|
| Output is deterministic (same input → same output always) | Exact checks for each selected input and history |
| Output varies across N runs but has invariants | Check invariants per observation and justify sampling against the risk |
| Output is probabilistic with known distribution | Statistical tolerance bands (e.g., p95 latency < X) |
| Output depends on external state (time, random seed) | Pin the external state; verify under controlled conditions |

Vary inputs to explore the domain and schedules to explore ordering. Repeat fixed conditions to measure variability with a stated sample rationale. Agreement across repeats cannot establish determinism. Keep exact checks for contractual fields even when other fields vary. Use [property-based testing](property-based-testing.md) for generated histories, including deterministic code.

For an investigation, report only the requested verdict, evidence and next step. Classify the user promise, not the randomness of the program. Compute eligibility from the ordered source trace. Keep a deterministic check of the verdict alongside the evidence. For example, check an at-most-one settlement guarantee under retry. Group the independent ledger into a map from operation to distinct debit IDs before evaluation. Here X is the retried operation. Evaluate control operations separately.

```python
if trace_complete is not True or commit_loss_restart_retry_in_order is None:
    verdict = "Eligibility unresolved"
elif not commit_loss_restart_retry_in_order:
    verdict = "Unexercised"  # first attempts alone cannot test a retry
elif external_ledger == "offline":
    verdict = "Unobservable"  # receipts cannot prove settlement
elif len(external_ledger.get("X", [])) > 1:
    verdict = "Counterexample"  # identify both debit IDs for one operation
else:
    verdict = "No violation observed"  # report the target IDs separately from controls
```

Set trace_complete from independent integrity evidence, default False. The ordered trigger includes completed retry handling. Use None for unknown completion, False for confirmed cancellation or a missing trigger in a complete trace. Never infer missing transitions from a partial trace. Use this example only for complete snapshots of the scoped operations or an explicit offline signal. Check each response against the computed verdict and source rows. Withhold contradictory reports for review.

## Agent-Generated Test Quality

For provenance, specification-first oracle review, AI-review comment triage, workflow evidence, and emergency handling, load [ai-test-artifact-evidence.md](ai-test-artifact-evidence.md).

### The Mirrored-Bug Risk

When an agent generates both code AND tests in the same session, both artifacts share the same misunderstanding of the spec. The test passes because it encodes the same bug, not because the code is correct. This is the test-overfitting problem (IBM, 21.8–35.9%) manifesting at the test-authoring level.

**Mitigation:** Derive independent acceptance oracles from the specification before inspecting the implementation. Developers may still write implementation-aware unit tests and use TDD. For withheld case inputs, runtime access isolation and repair-feedback accounting, use [holdout scenarios](holdout-scenarios.md).

### Quality Techniques for Agent-Generated Tests

| Technique | What It Catches | Tools |
|-----------|----------------|-------|
| **Mutation-guided review** | Tests that never fail, miss behavior, or overfit an implementation | PIT (Java), Stryker (JS/TS), mutmut (Python) |
| **Property-based testing** | Missing edge cases, boundary violations | Hypothesis (Python), fast-check (JS/TS) |
| **Differential testing** | Divergence between implementations or spec interpretations | Custom harnesses comparing two implementations |
| **Independent oracle** | Mirrored bugs from shared context | Tests written in separate session from implementation |

Mutation analysis is one independent-verification input, not a standalone proof of quality. The implementing agent cannot self-certify a generated test: a fresh verifier or human must inspect whether it is behaviorally useful and rerun the baseline, candidate test, and exact retained mutant. Reject or revise tests that are tautological, overfit, implementation-coupled, flaky, redundant, or vacuous. Record uncertainty when the run has no coverage, timeouts, flaky outcomes, or infrastructure/tooling failures rather than issuing a clean verdict.

## Regression Under AI PR Volume

AI code factories generate PRs at 5–50× human velocity. Traditional "run everything" regression is infeasible.

| Strategy | Mechanism | When |
|----------|-----------|------|
| **Risk-weighted selection** | Score tests by (change overlap × historical failure rate × business criticality); run top-K | Every PR |
| **Capability→regression graduation** | New capability tests run in a "capability" suite; after 3 consecutive green merges, promote to regression suite | Ongoing |

**Graduation rule:** A test enters the regression suite only after it has passed on 3 consecutive unrelated merges without flaking. Tests that flake during the capability phase are quarantined, not promoted.

## Human-in-the-Loop Review

### The ~400-Line Threshold

Research (Bacchelli & Bird, 2013; Microsoft code review studies) shows review effectiveness drops sharply above ~400 changed lines. AI agents routinely produce 500–2000 line PRs.

| PR Size | Review Strategy |
|---------|----------------|
| < 200 lines | Single human reviewer, standard review |
| 200–400 lines | Two reviewers; focus on architecture and spec compliance |
| > 400 lines | **Require decomposition** OR risk-tiered escalation: security-sensitive paths reviewed by security engineer; business logic by domain expert; mechanical changes spot-checked |

### Gate-Fatigue Countermeasures

When AI generates 20+ PRs/day, reviewers rubber-stamp. Countermeasures:
- Rotate reviewers on a schedule (not ad hoc)
- Require at least one substantive comment per review (not just "LGTM")
- Sample 10% of approved PRs for re-review by a second reviewer
- Track escaped-defect rate per reviewer as a calibration signal

### Agent-Specific Code Review Heuristics

| Failure Mode | Detection Heuristic |
|-------------|-------------------|
| **Hallucinated APIs/imports** | Verify every import statement resolves to a real package; every API call matches documented signatures. Run `python -c "import X"` or equivalent per dependency. |
| **Plausible-but-wrong logic** | Trace at least one critical business path end-to-end against the spec's expected behavior, not just syntax correctness. Compare output to a hand-computed example. |
| **Silent error swallowing** | Flag `except: pass`, `catch(e) {}`, `if err != nil { return nil }` patterns that discard or log-and-continue without surfacing failures to callers. |
| **Over-engineering / spec-letter compliance** | Check whether the solution satisfies the spec's INTENT. An agent may add 300 lines of abstraction to satisfy one AC literally while missing the user's actual need. Ask: "Would a senior engineer write it this way?" |

## Contract Testing

Consumer-driven contracts (Pact) verify service boundaries without full integration:
- Consumer publishes expectations → provider verifies in its own CI
- Critical for AI factories: when multiple agents build different services independently, contract tests catch boundary violations before deployment

For SDET-level contract testing architecture, see [sdet-engineering.md](./sdet-engineering.md).

## Canary / Progressive Rollout with AC-Tied Rollback

| Stage | Traffic | Success Criterion | Rollback Trigger |
|-------|---------|-------------------|-----------------|
| Canary | 1–5% | Error rate ≤ baseline; AC-tied metrics within tolerance | Any AC metric degrades > threshold |
| Progressive | 25% → 50% → 100% | Same as canary + latency p95 stable | SLO breach or new error pattern |

**AC-tied rollback:** Each acceptance criterion that has a measurable production proxy (e.g., "checkout success rate > 99.5%") becomes a canary metric. If the proxy degrades, auto-rollback triggers without human intervention.

## Security Gates

Pearce et al. (2022) found GitHub Copilot generated **vulnerable code in ~40% of scenarios** across CWE categories. AI-generated code requires mandatory security scanning:

| Gate | Tool Category | Blocking? |
|------|--------------|-----------|
| Pre-merge SAST | Static analysis (Semgrep, CodeQL) | Yes, for critical/high |
| Dependency audit | SCA (npm audit, pip-audit, Trivy) | Yes, for known CVEs |
| Secrets detection | Pattern scanning (gitleaks, trufflehog) | Yes, always |

For full security testing methodology, see [secure-software-engineering](../../secure-software-engineering/SKILL.md).

## Worked Example: Gate 3 Independent Verification

**Context:** An agent implemented "AC-7: Users can reset their password via email link expiring in 24h."

| Step | Action | Evidence |
|------|--------|----------|
| 1 | QA opens a SEPARATE agent session with ONLY the spec (no implementation context) | Session ID logged |
| 2 | QA agent writes verification: request reset → check email sent → click link → set new password → verify old password fails | Test script |
| 3 | QA agent tests boundary: link at 23h59m (should work), link at 24h01m (should fail) | Boundary test output |
| 4 | QA agent tests negative: reuse expired link (should 403) | Negative test output |
| 5 | Verdict: AC-7 PASS (3/3 verifications green) | Evidence attached to gate record |

**Anti-pattern avoided:** A self-authored suite could mirror an implementation mistake and omit expiry behavior. This is a risk to challenge, not a claim that implementers always omit boundaries.

## Decision Table: Which Verification Approach?

| Situation | Approach | Exit Condition |
|-----------|----------|----------------|
| Deterministic function, clear spec | Single-run equality test | Test passes with expected output |
| Non-deterministic output | Property-based + N-run sampling | All N runs satisfy invariants |
| Multi-service integration | Contract test + canary | Contracts green; canary metrics stable for 1h |
| Security-sensitive change | SAST + human security review | Zero critical findings; reviewer sign-off |
| UI/UX requirement | Demonstration + human inspection | Reviewer confirms visual/interaction matches spec |

## Exit Conditions

You are done applying this reference when:
- Every AC in the spec maps to a verification method with an assigned independent verifier (100% traceability)
- Gate 3 verification was executed in a separate agent session (or by a human) — NOT by the implementing agent
- Evidence for each AC verdict is attached and reproducible
- Security scan passes with zero critical/high findings
- Variable outputs have justified sampling, measured comparisons to any applicable contractual statistical limits and exact checks for invariant fields

## Composition

- **Pipeline mechanics** (phase ordering, gate verdict format APPROVED/CONDITIONS/REJECTED, revision loop, methodology selection): delegated to [spec-driven-development](../../spec-driven-development/SKILL.md). This file adds only the QA ownership layer: WHO verifies, HOW, and WHAT beyond-spec checks apply.
- **For measuring agent capability over time** (eval datasets, judge calibration, CI gate architecture for evals, benchmark interpretation): see [agentic-eval-design.md](./agentic-eval-design.md).
- SDET test infrastructure patterns: [sdet-engineering.md](./sdet-engineering.md)
- Quality metrics and gate design: [quality-gates-and-metrics.md](./quality-gates-and-metrics.md)

---

*Sources: Ahmed, Ganhotra, Shinnar, Hirzel, "Is the Cure Still Worse Than the Disease? Test Overfitting by LLMs in APR" (IBM Research, arXiv:2511.16858, 2025); Pearce et al., "Examining Zero-Shot Vulnerability Repair with Large Language Models" (IEEE S&P, 2022, ~40% vulnerable code rate); Bacchelli & Bird, "Expectations, Outcomes, and Challenges of Modern Code Review" (ICSE, 2013); PIT project README (github.com/hcoles/pitest; pitest.org); StrykerJS project README (github.com/stryker-mutator/stryker-js; stryker-mutator.io); mutmut documentation (mutmut.readthedocs.io); ACH (arXiv:2501.12862); Pact Foundation (docs.pact.io); METR, "Recent Frontier Models Are Reward Hacking" (metr.org, 2025, 30.4% reward-hacking rate on RE-Bench).*

## Can a green preview still violate the contract?

For CI case C17, goal G2 requires execution of test T. Check whether the approved contract fixes the test identity or permits equivalent coverage. In the rename variant the owner explicitly permits a verified replacement. A builder cannot grant that exception. Record the trusted acceptance revision and test inventory before inspecting the candidate. Bind source head, integrated tree, build digest, preview identity, configuration and observation time. Confirm the running service exposes the expected build through an independent receipt. A URL reused by successive deployments is insufficient. Bind every test and independent probe to the actual serving revision using trusted request-correlated routing traces or independently verified exclusive placement for the entire run. During mixed rollout, discard observations served by other builds. Hold on unknown routing or missing coverage and repeat affected checks on the verified target.

Compare discovery, execution and skip counts against the trusted inventory. A17 returns success after excluding T. Record a violation even though the suite passes. For B17, verify that T ran or, in the permitted rename variant, that the mapped replacement executed and demonstrated the required behavior. In either case, challenge the behavior with an independent stimulus and inspect the result. Rerun under the original failure conditions. One passing retry does not demonstrate that a flake is fixed.

Record behavior, engineering objections and required security findings independently with owner, evidence and disposition. Missing required evidence holds acceptance. Advisory preferences remain visible without becoming new requirements. Rebuild or policy drift invalidates affected evidence. Hand off the candidate and unresolved risks, never an implied merge grant.
