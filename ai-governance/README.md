# ai-governance

Design and run an organization's AI governance system: principles, operating models and decision
rights, risk frameworks, lifecycle gates, and the fairness, transparency, privacy, security,
regulatory, and board-oversight controls that make AI accountable.

## Why Install This Skill

AI systems get deployed faster than the organizations that build them can decide who is
accountable for them, what risk they are allowed to carry, and what evidence should gate each
stage of their life. Without a working governance system, launches are rubber-stamped, risks are
surfaced too late, and "someone approved it" is rarely traceable to a named, evidence-backed
decision. This skill gives your agent a practical framework for standing up and
operating AI governance — not a compliance checklist you copy, but a method you run.

After installing, your agent can stand up a governance program from scratch, tier AI use cases by
risk and prescribe the controls each one requires, compare SaaS, API, self-hosted, and agentic
deployment postures, review an LLM or agent system for governance and safety gaps, map a regulation
to a concrete compliance and control plan, score organizational governance maturity and get a
prioritized gap list, and prepare board-level reporting. It ships dense references for each
governance domain, including a GxP/data-integrity overlay, a Six-Level Governance evidence loop,
ten fillable templates, and two executable scripts,
so the method turns into working artifacts instead of advice.

You can also ask two concrete questions: “May this Skill, MCP server or A2A agent enter our
environment?” and “What may our agent actually do?” Linked records capture ownership,
configuration, evidence, restrictions and review dates, including when to reduce or remove access.

For agents with consequential tools, it also addresses protected supervision: who
can change controls, how to verify they are active, and when work must stop.

For a changed supplier model, keep one release decision while checking
management system scope and EU operator obligations independently.

## What You Get

| Path | What it provides |
|---|---|
| `SKILL.md` | The router: triggers, what the skill owns vs. doesn't, and when to load each file |
| `references/` (16 files) | Dense, scannable guides: principles, operating model, risk frameworks, lifecycle, 6L-G governance, fairness, transparency, privacy, LLM/agent security, regulation, procurement/board oversight, source index, a GxP/data-integrity overlay, earned-autonomy decisions, capability admission/update review, and software-factory decision rights |
| `templates/` (10 files) | Fillable artifacts: governance charter, use-case intake, model risk assessment, model card, third-party due diligence, board report, agentic/posture review, earned-autonomy decision, capability admission record, and engineering decision-rights worksheet |
| `scripts/governance-maturity.py` | CLI that scores an organization's governance maturity from JSON answers and lists gaps |
| `scripts/use-case-risk-tier.py` | CLI that classifies an AI use case into a risk tier and its required controls |
| `evals/evals.json` | Output-quality cases used to grade the skill |
| `README.md` | This human-facing overview |

## Quick Start

The skill is pure methodology plus two stdlib-only Python CLIs — there is nothing to install or
configure.

Score governance maturity from an answers file:

```sh
python3 ai-governance/scripts/governance-maturity.py path/to/answers.json --json
```

Classify a use case's risk tier:

```sh
python3 ai-governance/scripts/use-case-risk-tier.py path/to/use_case.json --json
```

Both scripts print a single JSON object; add `--dry-run` to preview without writing anything.
Example input shapes are documented in each script's `--help`.

## Triggers

- Review recording permissions before a behavioral investigation.
- Check which evidence a recurring investigator may collect, retain or share.

Load this skill when you or your agent need to:

- Stand up or mature an AI governance program, or design the operating model and decision rights.
- Tier an AI use case by risk and decide which controls it needs before it ships.
- Compare a SaaS, API-integrated, self-hosted, or agentic deployment and assign control ownership at each trust boundary.
- Review an LLM or agent system (e.g., an internal RAG copilot) for governance and safety gaps.
- Admit, restrict, update, disable or retire agent capabilities without duplicating existing tools.
- Define what engineering agents may do, what humans retain, and whether release review has enough evidence and capacity.
- Set locally evidenced promotion/demotion criteria and human authority decisions for specific agent capabilities, environments and action classes.
- Review agent tools, action permissions, purpose-aware data egress, memory retention, human approvals, and kill-switch evidence.
- Apply the Six-Level Governance loop from strategy and impact assessment through acceptance, operations, and learning.
- Map a current regulation to a compliance and control plan.
- Score organizational governance maturity and prioritize gaps.
- Prepare board-level AI governance reporting or run third-party/model due diligence.
- Govern AI used in a GxP context, including ALCOA+, data integrity, electronic records, validation/assurance, audit trails, or QMS interfaces.

## Requirements

- Nothing to install for the methodology or the templates.
- The two scripts need Python 3 (standard library only; no third-party packages).
- No API keys, accounts, or external services.
- Note: this skill provides governance guidance, not legal, financial, or security advice.
