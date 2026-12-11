# system-one — Typed probabilistic decisions inside deterministic software

## Why Install This Skill

Use System One when software needs a bounded judgment—such as a ticket route,
risk flag, or tool choice—while exact policy and actions remain inspectable
code. The skill covers hosted Jev and Gemini Decision 1, local Laya and CLM, and newer open candidates,
including experimental Strands Decider. It helps teams evaluate outputs without
treating confidence as permission or ground truth.

You'll find decision contracts, integration patterns, calibration and
comparison methods, and private-model operations. DevOps examples cover
diagnostic tests, repair invariants, telemetry routing, and durable decisions.
Cascade guidance shows how to validate confidence-based escalation. Use these to
compare actual workloads, establish fallback and readiness behavior, and avoid
copying a demo threshold into production.

The question-design guide shows how to make instructions self-contained, select
exact values from source candidates, and handle uncertainty and speculative
branches. It also routes hosted integrations to current provider docs so the
dated Jev snapshot is not mistaken for a live contract. Worked patterns cover
progressive-disclosure skill suggestions and narration-to-media matching through
textual captions; the ecosystem radar tracks OpenAI Decisions API as a dated
preview candidate.

For semantic code linting, the skill shows how to turn a maintained rule into a
typed check, distinguish local post-edit feedback from a repository scan, and
evaluate detection separately from verified repairs and completed tasks. It
starts semantic checks as advisory and requires independent evidence before a
blocking CI gate.

## What You Get

Routing for authoritative business rules and their independent translation checks.

| Directory | Purpose |
|---|---|
| `SKILL.md` | Decision contracts, integrations, evaluation boundaries, and task routing |
| `references/` | Pilot design, model/provider guides, comparisons, DevOps decisions, validated escalation, semantic linting, hosting, and troubleshooting |
| `references/taxonomy-drift-pilot.md` | Compare how rules, local models and Jev adapt when labels change, with an offline smoke test |
| `references/pairwise-ranking.md` | Score versus pairwise Choice, comparison schedules, aggregation limits, and measured Jev tradeoffs |
| `references/question-design.md` | Self-contained questions, source-candidate extraction, uncertainty, speculative branches, and preference versus veto semantics |
| `references/gemini-decisions.md` | Google and OpenRouter contracts, multimodal inputs, and migration checks |
| `references/tool-call-gate-evaluation.md` | Matched test cases, context ablations, and threshold stability for tool-call gates |
| `templates/` | Decision/action contracts, cascade qualification, execution records, benchmarks, lint rules, and feedback evaluation |
| `scripts/` | Offline probes and demos, analyzers, private adapters, and optional evaluation tools |
| `examples/`, `tests/`, `evals/` | Synthetic fixtures, offline tests, and versioned output-quality cases |

## Quick Start

Try the offline probe and routing demo (no model call):

```bash
python3 scripts/systemone_probe.py --request examples/request.json
python3 scripts/decision_demo.py
```

Then open `references/question-design.md` for question wording and candidate
selection, or `references/worked-decision-pilot.md` for a first evaluation. For
semantic lint feedback, open `references/semantic-lint-feedback.md`; for
incident workflows use `references/devops-decision-patterns.md`; for
confidence-based escalation use `references/selective-judgment.md`. Hosted Jev
integration steps are in `references/jev.md`, which directs readers to refresh
against live provider documentation. Self-contained qualification probes cover
arithmetic, freshness, dependencies, and useful relevance versus topical overlap.

The Jev guide covers the 1.14 release and experimental images, Box localization,
and longer context. General examples prefer `jev-latest`; on 2026-10-15 that
still means 1.13.0, while `jev-preview` selects 1.14.0. Experimental features
require separate opt-in headers and workload checks. Bundled text probes do not
implement those extensions.

Live Jev probes require `--live` and a provider credential in an environment
variable; never place credentials in source or browser code.

## Triggers

Use this skill for Jev, Gemini Decision 1, Laya, CLM, or experimental Strands Decider; typed Choice/Score/Noul decisions or experimental Jev image/Box integration; routing
or calibration based on model judgment; DevOps decision support; validated
escalation; private model hosting; and semantic code linting or post-edit
feedback. It is not for style-only linting, exact policy checks, ordinary
open-ended generation, or generic model serving.

## Requirements

- Current provider documentation access for revisions and licenses.
- Jev: a TypeSafe or supported gateway credential and outbound HTTPS.
- Laya: Python 3.10+, PyTorch/Transformers, Hugging Face access or a pinned
  local model bundle, and enough CPU/GPU/MPS memory for the selected checkpoint.
- CLM: a pinned Qwen3-8B pooling encoder and matching projection head; local
  serving uses vLLM, PyTorch, and enough accelerator memory for the encoder.
- Offline probes and demos use Python's standard library. Live inference needs
  the relevant provider or model dependencies and access.
- Docker is optional for the private-service container example; TLS ingress,
  secret management, and operational monitoring are supplied by your platform.
