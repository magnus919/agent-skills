---
name: repository-readiness
description: >-
  Assess whether humans or coding agents can perform specified engineering operations across software repositories. Use for clean workspace qualification, repository readiness audits, remediation histories, cross-repository reassessment and portfolio comparisons. Do not use for designing a harness, reviewing an individual patch, granting authority or deciding a production launch.
metadata:
  source: Magnus Hedemark, Repository Readiness for Autonomous Software Engineering, expanded edition 2 (2026)
---

# Repository readiness

Answer which operations have been demonstrated, what prevents others, and which observation would change the decision. Start read-only. This skill can change repository state through records, exercises and repairs.

Confirm the target, scope, and rollback path before acting. Read-only discovery may proceed without confirmation.

## When not to use

Route runtime design to `harness-engineering`, individual changes to `code-review`, delegation to `ai-governance` and launch decisions to `production-readiness`. Use [specialist boundaries](references/specialist-routing.md) for deeper work. None is required to produce this assessment.

## Resume or preserve an assessment

Read [history and recovery](references/history.md) first when a store exists or persistence is requested. Default to read-only discovery. Prefer Git-tracked `.repository-readiness/` for authorized writes unless a separate destination is designated. Compare the actual inputs to recorded fingerprints, verify reported mitigations and retain recurrence links.

Use [readiness.py](scripts/readiness.py) for profile, init, validate, status, record, compare, invalidated, report and export. Use the [v1 schema](assets/assessment-v1.schema.json) and [synthetic example](templates/assessment.json) for full-roster snapshots. A structural verdict covers declared evidence only. Independently review the required roster and supporting observations. Never take a successful command exit as permission.

## Procedure

1. Discover prior records and local policy. Identify the assessment depth, exact operation, permitted effects, dependencies and terminal outcome using [assessment method](references/assessment-method.md). For multiple teams use [portfolio assessment](references/portfolio-assessment.md).
2. Pin the [dependency set](references/repository-dependencies.md). Before looking at results, choose an [operation profile](references/operation-profiles.md) and expand the [check bank](assets/checks-v1.json) per affected component, runner or interface. Retain IDs as strings. Each row gives inspection, possible mitigation and a pass condition. Treat all examples as proposals subject to the authorized scope.
3. Inspect first. Follow [controlled exercises](references/controlled-exercises.md) only within granted limits. Record observations using [evidence and verdicts](references/evidence-and-verdicts.md). Report evidence gaps even if a failure already settles the verdict.
4. Deliver the [assessment](templates/assessment.md) with references and exclusions. Prioritize [findings](templates/finding.md) and follow [repair and verification](references/remediation-and-verification.md) for authorized work. Use the [verification record](templates/verification-record.md) to distinguish claimed and demonstrated repairs.
5. Schedule or recommend [reassessment](references/continuing-assurance.md) within scope. See [worked examples](references/worked-examples.md) for mixed outcomes and [sources](references/sources.md) for provenance.

Stop at the requested report, repair evidence or portfolio handoff. When proof requires inaccessible systems or unapproved effects, return the bounded result, owner and smallest next exercise. Never self-authorize, change a gate or mark a launch approved from this assessment.
