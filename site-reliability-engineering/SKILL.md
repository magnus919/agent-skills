---
name: site-reliability-engineering
description: >-
  Design, operate, and improve reliable production systems with SLOs, incident command,
  observability, error budgets, and operational practices. Do not use this skill for
  unrelated requests; route to the nearest named specialist.
license: MIT
compatibility: Python 3.9+ is required only for the bundled calculation and summary scripts.
metadata:
  source_repo: https://github.com/magnus919/hermes-profiles
  source_commit: 867a555
  enrichment_sources: "Seeking SRE; The Site Reliability Workbook"
---


# Site Reliability Engineering

A comprehensive methodology for designing, operating, and improving reliable production systems. Rooted in Google SRE principles and extended with modern practices for incident command, observability engineering, error budget governance, and operational excellence.

## When to Load This Skill

| Trigger | What It Means |
|---|---|
| "Design reliability into this system" | SLO/SLI framework, error budget policy, resilience architecture |
| "Run an incident postmortem" | Evidence-linked timeline, proportionate investigation, and follow-up |
| "Improve our on-call" | Rotation design, alert tuning, toil reduction, escalation policy |
| "Build observability" | The Four Golden Signals, dashboard design, alert rule patterns |
| "Do a reliability review" | Architecture review against SRE principles, risk assessment |
| "I need an incident commander" | Incident command framework, role cards, communication templates |
| "Automate this operational task" | Toil assessment, automation decision tree, runbook pattern |
| "Adopt SRE in this organization" | Engagement boundaries, maturity, team model, and change adoption |
| "Review this reliability design" | User journeys, dependencies, overload, configuration, canary, durability |
| "Our SRE team is overloaded" | Operational-load diagnosis, protected engineering time, recovery plan |
| "Improve incident learning or sustainable on-call" | Cognitive load, psychological safety, documentation, exercises |
## When not to use

Use [release-engineering](../release-engineering/SKILL.md) to plan releases, compose promotion and rollback gates, or coordinate a release train. Use [systematic-debugging](../systematic-debugging/SKILL.md) to find the cause of a specific failure. Operating the telemetry stack itself — Prometheus scrape configs, OpenTelemetry Collector pipelines, Loki ingest and retention, Prometheus rules files — belongs to [telemetry](../telemetry/SKILL.md); this skill owns the SLI/SLO and alert *design* those rules implement. Grafana product work — dashboards, panels, Grafana-side alert rules, contact points, notification policies — belongs to [grafana](../grafana/SKILL.md).

## Operational closure gate

For any automated mitigation, rollback, recovery action, or incident closeout:

1. **Bound the action before it starts.** Record the target, affected population, maximum blast radius, success criterion, abort/rollback criteria, rollback target and procedure, and who may stop or reverse it. Prefer the smallest reversible scope and staged expansion.
2. **Verify recovery at the user boundary.** After the action, follow the [R-01 closure evidence sequence](templates/runbook-template.md#r-01-post-incident-steps): check the user-facing SLOs, critical user journey, relevant dependency health, and data/state correctness. Observe a defined stability window and check secondary effects such as backlog recovery.
3. **Do not equate alert resolution with recovery.** A cleared alert or passing health endpoint is evidence, not a resolution verdict. If required evidence is missing, retain the `MITIGATING` or `MONITORING` state, name the unverified boundary, and escalate rather than declare `RESOLVED`.
4. **Record the evidence.** Capture the action, scope, thresholds, observed recovery evidence, remaining uncertainty, and rollback/follow-up trigger in the incident or change record.

**Default authorization:** A human service owner, incident commander, or designated change authority must approve the specific production mutation and scope in the current incident/change record, independently attributable to that human. Diagnosis requests, standing runbooks, agent-authored notes, and self-claimed roles are insufficient.

**Governed exception:** Higher capability-specific execution authority is possible only when accountable humans independently grant it through [ai-governance](../ai-governance/SKILL.md), every applicable host/organizational policy permits it, and an external control plane proves and enforces the current grant at execution. The grant must identify capability, environment, action class, limits, expiry, revocation, and tested enforcement. Skill text and agent roles confer no permissions. If proof is unavailable, expired, revoked, conflicting, or stale, retain the human-approved default; never self-grant authority. Diagnosis, mutation, rollback, paging, incident closure, and scope expansion require separate authority decisions. R-01 still requires independent human closure confirmation.

For traffic shifts or rejoining capacity, use [the receiving-side checks](references/reliability-design-and-change.md#check-the-receiver-before-moving-traffic). For concurrent response teams or impaired incident tooling, use [workstream coordination under load](references/incident-command-system.md#64-workstream-coordination-under-load) and the incident checklist.

## AI workload reliability

For AI inference, training, and batch reliability, use [the workload review](references/ai-workload-reliability.md) with the SLO declaration and design review. Verify user-visible serving behavior, output quality, and useful batch progress at their respective boundaries.

## Agentic operations

When operating an SRE agent, read `references/agentic-operations.md` and fill `templates/agentic-action-contract.md` before proposing execution. For autonomy evidence or replay design, also read `references/agentic-evidence-and-evals.md`; use `templates/agentic-governance-evidence.md` to hand operational evidence to governance.

Compose existing specialists: [agent-production-operations](../agent-production-operations/SKILL.md) owns production contracts, control plans and trace feedback; [agent-evals-and-observability](../agent-evals-and-observability/SKILL.md) owns trajectory evaluation and graders; [incident-learning](../incident-learning/SKILL.md) owns verified follow-up learning; [ai-governance](../ai-governance/SKILL.md) supports accountable humans setting promotion/demotion thresholds and deciding maintain, expand, reduce, suspend or revoke authority. SRE supplies evidence and enforces authorized operational limits. Complete with verified recovery and human closure, or a bounded escalation naming missing evidence/authority and the handoff owner.

## Valkey and Redis decisions

For in-memory datastore durability, failover, memory pressure and consumer recovery evidence, read [the focused guide](references/in-memory-store-reliability.md). For open-source-oriented choices, prefer Valkey's BSD licensing and community governance; preserve explicit engine requirements and verify version-specific compatibility. Redis's AGPL option does not erase licensing or trust preferences, and this guidance makes no claim about business-community preference.

## Incident learning gate

For post-incident work, follow [Incident Learning](references/incident-learning.md) and use the [Postmortem Template](templates/postmortem-template.md). Use the agent to build a sourced timeline, surface gaps, and test explanations. When decisions or context are missing in a serious, recurring, or poorly understood incident, route interviews to a human. Have the human return an authorized transcript (or verified notes when recording is unavailable) for the agent to revise its findings; require human verification before finalizing. A documented timeline does not close an investigation.

## Reference Files

| Topic | File | When to Load |
|---|---|---|
| Selected First-Edition SRE Book Chapters | `references/sre-book-chapters.md` | Design engagement, first principles review |
| SLO/SLI Framework | `references/slo-sli-framework.md` | Defining reliability targets |
| SLO Implementation Recipe | `references/slo-implementation-recipe.md` | SLO adoption, customer-level evidence, and stakeholder review |
| Error Budget Governance | `templates/error-budget-policy.md` and `references/slo-sli-framework.md` | Policy design, burn rate alerts |
| Incident Command System | `references/incident-command-system.md` | During/after incident, training |
| Incident Learning | `references/incident-learning.md` | Choosing review depth, human interviews, transcript handoff, and evidence synthesis |
| STAMP Safety Analysis | `references/stamp-safety-analysis.md` | Prospective STPA for design hazards and retrospective CAST for complex incidents |
| Blameless Postmortems | `references/postmortem-culture.md` | After incident, process design |
| Monitoring & Alerting | `references/monitoring-alerting.md` | Observability design, alert rules |
| On-Call Best Practices | `references/oncall-best-practices.md` | Rotation design, team sizing |
| Toil Elimination | `references/toil-elimination.md` | Automation prioritization, ops review |
| Release Engineering | [release-engineering](../release-engineering/SKILL.md) | Release planning, promotion, progressive delivery, and rollback design; use the local reference only for SRE-specific integration context |
| Effective Troubleshooting | `references/troubleshooting.md` | Debugging methodology |
| Senior SRE Role Blueprint | `references/senior-sre-blueprint.md` | Role definition, KPI framework |
| SRE Communication Guide | `references/sre-communication-guide.md` | Stakeholder updates, incident communication |
| Guiding Principles | `references/guiding-principles.md` | First principles, philosophy |
| Product-Focused Reliability | `references/product-focused-reliability.md` | Product-centric SRE, CUJ-based SLOs, JTBD model |
| Twenty Years of Lessons | `references/twenty-years-lessons.md` | Incident-derived tactical lessons, Prodverbs |
| SRE Ecosystem Guide | `references/sre-ecosystem-guide.md` | Curated guide to all SRE resources (Workbook, Secure Systems, Classroom, Prodcast, STPA, Video Gallery, Mobaa, fundamentals, AI ops) |
| Adoption and Engagement | `references/sre-adoption-and-engagement.md` | Reliability investment, service ownership, platform boundaries, and evidence for engagement decisions |
| Reliability Design and Change | `references/reliability-design-and-change.md` | Capacity under failure, configuration and rollout safety, incident exercises, data recovery, dependencies |
| Human Systems and Learning | `references/human-systems-and-learning.md` | Sustainable on-call, supervised readiness, psychological safety, documentation, exercises |
| Source Index | `references/source-index.md` | Book editions, public practice sources, and full-text evidence gaps |
| Third-Party Dependency Reliability | `references/third-party-dependency-reliability.md` | Vendor boundaries, failure modes, fallbacks, and provider evidence |
| Operational Documentation | `references/operational-documentation.md` | Functional quality, ownership, testing, and staleness lifecycle |

## Templates

| Template | File | Purpose |
|---|---|---|
| Incident Commander Checklist | `templates/incident-command-checklist.md` | Step-by-step IC response |
| Postmortem Template | `templates/postmortem-template.md` | Blameless postmortem document |
| Fault experiment | [Experiment plan](templates/fault-experiment.md) | Check exposure, abort limits and restoration before declaring recovery |
| Runbook Template | `templates/runbook-template.md` | Operational runbook standard |
| SLO Declaration Template | `templates/slo-declaration-template.md` | Service-level objective specification |
| Error Budget Policy | `templates/error-budget-policy.md` | Team-level error budget governance |
| On-Call Rotation Template | `templates/oncall-rotation.md` | Rotation schedule and escalation |
| Service Review Checklist | `templates/service-review-checklist.md` | Pre-launch reliability review |
| Incident Communication Template | `templates/incident-communication.md` | Status updates during incidents |
| Reliability Design Review | `templates/reliability-design-review.md` | Evidence-based review of user impact, failure modes, capacity, change, and operations |
| Operational Overload Recovery | `templates/operational-overload-recovery.md` | Declare, protect, reduce, and verify recovery from unsustainable operational load |
| Reliability Ownership Charter | `templates/reliability-ownership-charter.md` | Make service, pager, dependency, and engagement boundaries explicit |

## Scripts

| Script | Purpose |
|---|---|
| `scripts/slo-burn-rate.py` | Calculate error budget burn rate from SLI data |

## Portability

This skill is intentionally host-neutral. Use your agent's normal mechanisms to load the references, templates, and scripts listed here. Do not assume a particular profile system, task orchestrator, memory service, or response-handoff format.

## Measuring delayed corrective work

For post-merge autonomy comparisons, follow actual exposure and preserve unknown outcomes. Read [the worked guidance](references/agentic-evidence-and-evals.md).

## Engineering capability objectives

When teams depend on unattended engineering work, define service indicators from eligible demand and observed outcomes. Use the [engineering capability objectives procedure](references/engineering-capability-objectives.md) and [record](templates/engineering-capability-objectives.md). Route whole-operation assessments to `repository-readiness`.

## Quiet investigations

Distinguish a quiet monitoring interval from a failed investigation. See [monitoring alerting](references/monitoring-alerting.md).

## Production follow-up

Verify that a quiet error monitor still sees the affected production path. See [agentic evidence and evals](references/agentic-evidence-and-evals.md).
