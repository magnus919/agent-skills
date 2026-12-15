# Repository readiness qualification

The 75 checks adapt Magnus Hedemark’s *Repository Readiness for Autonomous Software Engineering*, expanded edition 2. IDs and page numbers refer to that edition. Each row maps a source exercise to the primary discipline for follow-up. The [portable check bank](../repository-readiness/assets/checks-v1.json) supplies the inspection, repair and pass condition. Coverage here means inclusion in the method. It does not mean all exercises have been performed.

| ID | Page | Topic | Check | Specialist |
|---|---|---|---|---|
| 01 | 19 | Task intake and acceptance | Intent | [spec-driven-development](../spec-driven-development/SKILL.md) |
| 02 | 19 | Task intake and acceptance | Acceptance | [spec-driven-development](../spec-driven-development/SKILL.md) |
| 03 | 19 | Task intake and acceptance | Ambiguity | [spec-driven-development](../spec-driven-development/SKILL.md) |
| 04 | 20 | Source boundaries and ownership | Inventory | [software-architecture-analysis](../software-architecture-analysis/SKILL.md) |
| 05 | 20 | Source boundaries and ownership | Dependencies | [software-architecture-analysis](../software-architecture-analysis/SKILL.md) |
| 06 | 20 | Source boundaries and ownership | Ownership | [code-review](../code-review/SKILL.md) |
| 07 | 21 | Executable documentation | Entry point | [technical-documentation](../technical-documentation/SKILL.md) |
| 08 | 21 | Executable documentation | Local rules | [technical-documentation](../technical-documentation/SKILL.md) |
| 09 | 21 | Executable documentation | Drift | [technical-documentation](../technical-documentation/SKILL.md) |
| 10 | 22 | Clean environment and dependencies | Toolchain | [platform-engineering](../platform-engineering/SKILL.md) |
| 11 | 22 | Clean environment and dependencies | Resolution | [platform-engineering](../platform-engineering/SKILL.md) |
| 12 | 22 | Clean environment and dependencies | Updates | [platform-engineering](../platform-engineering/SKILL.md) |
| 13 | 23 | Configuration and local services | Configuration | [harness-engineering](../harness-engineering/SKILL.md) |
| 14 | 23 | Configuration and local services | Dependencies | [harness-engineering](../harness-engineering/SKILL.md) |
| 15 | 23 | Configuration and local services | Isolation | [harness-engineering](../harness-engineering/SKILL.md) |
| 16 | 24 | Build and artifact integrity | Clean build | [release-engineering](../release-engineering/SKILL.md) |
| 17 | 24 | Build and artifact integrity | Packaging | [release-engineering](../release-engineering/SKILL.md) |
| 18 | 24 | Build and artifact integrity | Promotion | [release-engineering](../release-engineering/SKILL.md) |
| 19 | 25 | Mechanical code constraints | Formatting and lint | [qa-methodology](../qa-methodology/SKILL.md) |
| 20 | 25 | Mechanical code constraints | Type and data checks | [qa-methodology](../qa-methodology/SKILL.md) |
| 21 | 25 | Mechanical code constraints | Architecture | [software-architecture-analysis](../software-architecture-analysis/SKILL.md) |
| 22 | 26 | Test selection and failure signals | Discovery | [qa-methodology](../qa-methodology/SKILL.md) |
| 23 | 26 | Test selection and failure signals | Focused execution | [qa-methodology](../qa-methodology/SKILL.md) |
| 24 | 26 | Test selection and failure signals | Exit status | [qa-methodology](../qa-methodology/SKILL.md) |
| 25 | 27 | Test quality and reliability | Behavioral sensitivity | [qa-methodology](../qa-methodology/SKILL.md) |
| 26 | 27 | Test quality and reliability | Order dependence | [qa-methodology](../qa-methodology/SKILL.md) |
| 27 | 27 | Test quality and reliability | Flakiness | [qa-methodology](../qa-methodology/SKILL.md) |
| 28 | 28 | Interfaces and user journeys | Compatibility | [backend-engineering](../backend-engineering/SKILL.md) |
| 29 | 28 | Interfaces and user journeys | Interactive behavior | [qa-methodology](../qa-methodology/SKILL.md) |
| 30 | 28 | Interfaces and user journeys | Partial failure | [backend-engineering](../backend-engineering/SKILL.md) |
| 31 | 29 | Data changes and recovery | Migration paths | [migration-engineering](../migration-engineering/SKILL.md) |
| 32 | 29 | Data changes and recovery | Interrupted conversion | [migration-engineering](../migration-engineering/SKILL.md) |
| 33 | 29 | Data changes and recovery | Restore | [migration-engineering](../migration-engineering/SKILL.md) |
| 34 | 30 | Review gates and CI feedback | Required checks | [release-engineering](../release-engineering/SKILL.md) |
| 35 | 30 | Review gates and CI feedback | Reviewer authority | [release-engineering](../release-engineering/SKILL.md) |
| 36 | 30 | Review gates and CI feedback | Feedback time | [platform-engineering](../platform-engineering/SKILL.md) |
| 37 | 31 | Identity and confidential data | Least privilege | [secure-software-engineering](../secure-software-engineering/SKILL.md) |
| 38 | 31 | Identity and confidential data | Secret handling | [secure-software-engineering](../secure-software-engineering/SKILL.md) |
| 39 | 31 | Identity and confidential data | Personal data | [secure-software-engineering](../secure-software-engineering/SKILL.md) |
| 40 | 32 | Observability and diagnosis | Correlation | [site-reliability-engineering](../site-reliability-engineering/SKILL.md) |
| 41 | 32 | Observability and diagnosis | Health | [site-reliability-engineering](../site-reliability-engineering/SKILL.md) |
| 42 | 32 | Observability and diagnosis | Performance | [qa-methodology](../qa-methodology/SKILL.md) |
| 43 | 33 | Release and containment | Progressive delivery | [release-engineering](../release-engineering/SKILL.md) |
| 44 | 33 | Release and containment | Feature controls | [release-engineering](../release-engineering/SKILL.md) |
| 45 | 33 | Release and containment | Rollback | [release-engineering](../release-engineering/SKILL.md) |
| 46 | 34 | Interruption and escalation | Duplicate effects | [backend-engineering](../backend-engineering/SKILL.md) |
| 47 | 34 | Interruption and escalation | Runaway retries | [multi-agent-coordination](../multi-agent-coordination/SKILL.md) |
| 48 | 34 | Interruption and escalation | Human handoff | [multi-agent-coordination](../multi-agent-coordination/SKILL.md) |
| 49 | 35 | Governance and control integrity | Protected terms | [ai-governance](../ai-governance/SKILL.md) |
| 50 | 35 | Governance and control integrity | Revocation | [ai-governance](../ai-governance/SKILL.md) |
| 51 | 35 | Governance and control integrity | Loss of evidence | [agent-evals-and-observability](../agent-evals-and-observability/SKILL.md) |
| 52 | 36 | Learning from ordinary work | Failure intake | [harness-engineering](../harness-engineering/SKILL.md) |
| 53 | 36 | Learning from ordinary work | Hidden rescue | [harness-engineering](../harness-engineering/SKILL.md) |
| 54 | 36 | Learning from ordinary work | Rule improvement | [agent-evals-and-observability](../agent-evals-and-observability/SKILL.md) |
| 55 | 37 | Change intake and review packets | Routing | [technical-project-management](../technical-project-management/SKILL.md) |
| 56 | 37 | Change intake and review packets | Backlog validity | [technical-project-management](../technical-project-management/SKILL.md) |
| 57 | 37 | Change intake and review packets | Change summary | [code-review](../code-review/SKILL.md) |
| 58 | 38 | Workspace portability | Environment definition | [harness-engineering](../harness-engineering/SKILL.md) |
| 59 | 38 | Workspace portability | Repeat setup | [harness-engineering](../harness-engineering/SKILL.md) |
| 60 | 38 | Workspace portability | Hosting access | [harness-engineering](../harness-engineering/SKILL.md) |
| 61 | 39 | Dependency stewardship | Version divergence | [secure-software-engineering](../secure-software-engineering/SKILL.md) |
| 62 | 39 | Dependency stewardship | Unused dependencies | [secure-software-engineering](../secure-software-engineering/SKILL.md) |
| 63 | 39 | Dependency stewardship | Cost of adoption | [qa-methodology](../qa-methodology/SKILL.md) |
| 64 | 40 | Maintainability under change | Naming and discovery | [code-review](../code-review/SKILL.md) |
| 65 | 40 | Maintainability under change | Branch complexity | [qa-methodology](../qa-methodology/SKILL.md) |
| 66 | 40 | Maintainability under change | Obsolete paths | [code-review](../code-review/SKILL.md) |
| 67 | 41 | Assurance coverage | Coverage boundaries | [qa-methodology](../qa-methodology/SKILL.md) |
| 68 | 41 | Assurance coverage | Test traceability | [qa-methodology](../qa-methodology/SKILL.md) |
| 69 | 41 | Assurance coverage | Suite latency | [qa-methodology](../qa-methodology/SKILL.md) |
| 70 | 42 | Release records and change visibility | Release procedure | [release-engineering](../release-engineering/SKILL.md) |
| 71 | 42 | Release records and change visibility | Release notes | [release-engineering](../release-engineering/SKILL.md) |
| 72 | 42 | Release records and change visibility | Delivery history | [release-engineering](../release-engineering/SKILL.md) |
| 73 | 43 | Product feedback and resilience | Outcome signal | [product-analytics-and-measurement](../product-analytics-and-measurement/SKILL.md) |
| 74 | 43 | Product feedback and resilience | Failure isolation | [site-reliability-engineering](../site-reliability-engineering/SKILL.md) |
| 75 | 43 | Product feedback and resilience | Diagnostic depth | [site-reliability-engineering](../site-reliability-engineering/SKILL.md) |

## Additional handoffs

Use [privacy engineering](../privacy-engineering/SKILL.md) for evidence retention, [agent production operations](../agent-production-operations/SKILL.md) for live requalification, [production readiness](../production-readiness/SKILL.md) for launch decisions and [production excellence](../production-excellence/SKILL.md) for combined operational evidence.

## Repeating qualification

Run from the catalog root in the development test environment.

```sh
python3 -m pytest -o addopts= -q repository-readiness/scripts eval_runner/tests/test_selection.py
python3 scripts/validate-evals.py
python3 scripts/check-magnus-mode.py
ruby scripts/validate-skills.rb
```

All 38 readiness and selection tests passed locally. The local checks covered an installed copy outside the catalog, four starter rosters, a false green command, a failed and repaired consumer pair, a second worker reading copied state, changed rules, unavailable prerequisites, interruption and renewed evidence. The selection tests exercise the catalog’s real case discovery and five-skill limit. Treat fixture receipts as synthetic. No production exercise, live model assessment, independent human adjudication or delegation decision follows from these tests.

For cross-domain recommendations, apply the [production gates](../production-excellence/references/gates.md). A failed required recovery exercise blocks a positive recommendation for that target until a successful retest covers the same scope.
