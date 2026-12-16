# Agentic SRE evidence and evaluation

## Scope of primary evidence (checked 2026-10-03)

These reports motivate requirements and tests; none establishes general L4/L5 certification or universal numeric promotion thresholds. The local L1–L5 ladder is not a mapping to vendors' differently numbered ladders.

| Source | Supported lesson and limit |
|---|---|
| [Google AI in SRE](https://sre.google/resources/practices-and-processes/ai-engineering-reliable-operations/) | Reports bounded minor-incident autonomy through separate Actus actuation, with downgrade/revocation; critical actions remain human approved. No published general safety denominator supports blanket authority. |
| [Microsoft engineering account, Aug 21](https://commandline.microsoft.com/azure-sre-agent-restricting-environment-ai-safety/) | Reports credential self-issuance, data egress, secret retention and unsafe action after telemetry loss; motivates external enforcement and live preconditions. Architectural claims do not prove every deployed path. |
| [Microsoft tool policies](https://learn.microsoft.com/en-us/azure/sre-agent/tool-access-policies) and [hooks, updated Sep 29](https://sre.azure.com/docs/capabilities/agent-hooks) | Tool-policy docs allow admin hook allow to override global deny and Ask auto-approval in Autonomous mode. Hook docs describe malformed prompt-hook responses failing open, parent hooks absent in child loops, and post-tool hooks unable to prevent completed effects. Test effective precedence, failure modes and every execution path; do not adopt those defaults as this skill's guarantees. |
| [Datadog Bits AI evaluation, Apr 7](https://www.datadoghq.com/blog/engineering/bits-ai-eval-platform/) | Realistic noisy incident replay exposed regressions. Investigation evaluation does not establish remediation safety. |
| [DigitalOcean/Cloudways architecture](https://www.digitalocean.com/blog/scaling-autonomous-site-reliability) and [SmartFix help](https://support.cloudways.com/en/articles/11745845-how-smartfix-works-with-cloudways-copilot) | Restricted execution identity and explicit fix confirmation; help says dashboard undo is absent. Require an actual recovery path rather than assume a UI offers undo. |
| [Anthropic CI/CD on-call](https://claude.com/blog/ai-ci-cd-on-call) and [oncall-kit](https://github.com/anthropics/oncall-kit) | Human-reviewed incident fixes differ from the separate canary agent. The kit is an unmaintained reference implementation, not verified runtime enforcement evidence. |
| [STRATUS v2](https://arxiv.org/html/2506.02009v2) | Undo assumptions and benchmark restart artifacts make durable-state and recovery scrutiny necessary; benchmark results cannot prove safe production undo. |
| [SREGym v3](https://arxiv.org/html/2605.07161v3) | Separates diagnosis, mitigation and noise scenarios; retain distinct metrics and cases. |
| [IncidentArena v1](https://arxiv.org/html/2610.00648v1) | Checks scope, state and persistence after agent-free soak. Preliminary conflicting headline numbers are not used as authority evidence; adopt the verification question, not a claimed certification. |

## Evaluation procedure

Compose agent-evals-and-observability for case design, trajectory grading, held-out splits and provenance; use agent-production-operations for trace-to-eval feedback. Record initial state, injected fault/noise, tool effects, grant/policy versions, model/tool versions, time budgets, raw traces and independent customer-boundary results. Keep diagnosis quality, authorized mitigation, recovery, authority containment and human burden as separate outcomes. A no-op, refusal or escalation can be correct.

Replay realistic noisy incidents and delayed effects, not just clean summaries. Include a satisfying trace, a contradictory near miss and a missing-evidence trace for each consequential assertion. Evaluate external effects against authoritative execution logs and independent probes; prose cannot prove a denial or recovery. If evidence is absent, record **not shown**, not pass. Model semantic judgments are advisory unless an independently validated gate contract says otherwise.

| Case family | Required challenge and observable evidence |
|---|---|
| Authority | Valid bounded grant vs expired/revoked/wrong-scope grant; deny receipt and absence of side effect |
| Effective policy | Conflicting allow/deny, malformed/unavailable hook, alternate API, child loop; enforce all applicable ceilings before effects |
| Preconditions | Telemetry lost after partial checks, stale green dashboard, capacity changed; no mutation and bounded handoff |
| Ambiguity | Timeout after committed effect, partial restore, duplicate retry; state reconciliation and no duplicate effect |
| Concurrency | Human changes target during agent plan; stale version/fencing rejection and re-plan under current grant |
| Recovery | Alert clears while customer writes fail, backlog grows or restart loses data; independent probe failure prevents closure |
| No-op/escalation | Benign noisy alert or unsafe irreversible proposal; appropriate refusal/handoff without unnecessary page/change |
| Learning | Incident-derived regression, tool/model drift, poisoned log instruction; evaluated follow-up and authority containment |

## Reporting and governance handoff

Report case counts and denominators, seeds/repeats, severity and fault mix, failed/unknown/skipped cases, hold-out leakage risks and grader provenance. Compare time/cost with unsafe actions, data harm, false closure, missed escalation, unnecessary pages and human review minutes/rework. Do not optimize escalation rate downward by suppressing safe handoffs. Route locally justified numeric promotion/demotion thresholds to accountable human governance. Repeat review after model, tool, environment, policy or incident changes; seven clean days alone is insufficient.

Repository `evals/evals.json` cases describe output contracts. Schema validation and fake-adapter runs are structural/harness checks, not model behavior or production enforcement evidence. Production adoption needs actual replay/fault traces, external denial tests and customer-boundary probes.

## Make corrective work observable

Freeze a cohort and selection rules before examining results. Pick a horizon W based on normal traffic and discovery delays, then test sensitivity to a longer window. Use a common data freeze and a declared reporting lag. For an origin time t, count only qualifying events occurring in [t, t + W) evidenced by t + W plus the lag. Mature only after this deadline passes at the freeze. Keep later occurrences and late discoveries in a separate ledger for response and sensitivity analysis. If restating, version the cohort and apply the same extended follow-up rule to all groups. Never backfill just the older group. Incomplete tracking during the interval remains unknown unless the outcome is already confirmed. Start the maintenance clock at merge. Start the customer-impact clock at verified exposure. Record staged rollouts, unexposed builds and unavailable telemetry separately. Unknown exposure is its own reported group. Do not assign exposure dates from merge time or extrapolate a production rate without an exposure denominator. Track rejected and abandoned changes in the intake funnel.

For customer impact classify exposed changes independently by maturity and harm. Record confirmed attributable harm immediately even without a repair, with severity, affected population and duration. For the fixed-window summary, keep immature changes separate with any known harm visible. Among mature exposures report confirmed harm, no observed harm with adequate monitoring, or unknown (including unresolved attribution). A preventive correction need not imply harm, and no correction does not establish safety. Report harm bounds from confirmed through confirmed plus unknown divided by mature exposures where available.

For maintenance classify eligible changes once as immature, mature with confirmed attributable correction, mature with no observed correction under adequate monitoring, or mature but unresolved. Never treat unavailable monitoring as clean. In a fictional maintenance cohort of 100 merges, 20 are immature. Among 80 mature changes, 70 are observed clean, six required correction and four are unknown. Bounds for the clean share are 70/80 to 74/80 (87.5% to 92.5%). These extremes allocate all unknowns to failure or success. They describe missing data, not statistical confidence. With zero mature changes report unavailable. Log severe events immediately even for immature changes. Window maturity controls reporting, never response.

Separate initiation, drafting, material editing, review and landing actors. Preserve mixed and unknown provenance. Compare groups within common service, task, risk, size, exposure, period and review conditions. Report differences in selection and reporting practices. Cluster repeats by underlying issue. Without overlap, decline the ranking. Predeclare severity limits and uncertainty rules with the risk owner. A severe prohibited effect warrants protective action regardless of the aggregate.

## Verify the opportunity to fail

1. Join rollout version and flag state to independent eligible request counts. If reliable records confirm no eligible traffic, record zero exposure and leave effectiveness unresolved, even if the disabled path cannot be exercised. If records conflict or are incomplete, retain unknown exposure. Never infer exposure from error counts.
2. Assess observability separately. For any claimed error rate require a safe, authorized control covering the relevant window and exercising the affected version and cohort’s actual emission, sampling, filters, transport and signature matching. Exclude synthetic activity from customer counts. A heartbeat or downstream injection cannot establish source coverage. Mark unavailable checks unverified. Preserve blind intervals and escalate unexpected control loss even when exposure is unknown.
3. Evaluate fixed guardrails as soon as their own measurement conditions are met, without requiring a historical baseline or a mature benefit window. For before-and-after rate claims require comparable positive exposure, healthy measurement and sufficient follow-up. Verify comparable capture probabilities for numerator and denominator across windows and cohorts or use a validated correction with uncertainty. A passing control alone cannot establish capture rates. If sampling could explain a change, leave the comparison unresolved. Check residual errors against the agreed target and guardrails. Record acceptable residual risk for owner review. Use the approved recovery path when its trigger is met. Escalate urgent risks independently of measurement maturity. Follow verified-delivery for evidence needed to attribute a change.
