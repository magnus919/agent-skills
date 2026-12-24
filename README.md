# agent-skills

[![skills.sh](https://skills.sh/b/magnus919/agent-skills)](https://skills.sh/magnus919/agent-skills)

A collection of AI agent skills — reusable workflows, protocols, and knowledge packs for agentic systems. Skills follow the Agent Skills open format, making them compatible with any agent framework that supports the standard.

The project is also where I codify practical patterns for making agents more capable, governable, observable, and trustworthy in real work — from evaluations and production operations to AI governance, operating economics, and multi-agent collaboration.

[Install the full catalog](#installation) · [Start with a few skills](#install-a-workflow) · [Keep skills up to date](#updating-and-refreshing)

## Find a workflow

Start with the decision or job you have. These are links to existing skills, not
new skill names or runtime aliases. For authority, evidence, and stop conditions,
use the [agent-trust routes](references/agent-trust-routes.md).

To install only what a job needs, use the [selective-install examples](#install-a-workflow) below.

| What you want to do | Start with | Boundary |
|---|---|---|
| Take an issue through implementation and a verified PR | [neckbeard](neckbeard/SKILL.md) | Coordinates the software delivery lifecycle; specialists retain their methods |
| Launch or coach an Agile team, improve Scrum, or replan a release | [agile](agile/SKILL.md) | Covers team delivery and feedback across methods |
| Plan implementation of an approved spec | [implementation-planning](implementation-planning/SKILL.md) | Plans dependencies and verification; does not approve the requirement or implement it |
| Coordinate a team across agent harnesses | [multi-agent-coordination](multi-agent-coordination/SKILL.md) | Cross-agent ownership, context, communication and integration; runtime mechanics keep their owner |
| Fix an unreliable agent or build its runtime | [harness-engineering](harness-engineering/SKILL.md) | Instructions, tools, state, recovery and bounded loops; production operation has a separate owner |
| Review this patch or pull request | [code-review](code-review/SKILL.md) | Evidence-backed change review; does not implement the fix |
| Finish an authorized change through merge and verify it | [verified-delivery](verified-delivery/SKILL.md) | Carries existing delivery authority; never grants merge or deployment permission |
| Find the cause of a failing test or incident | [systematic-debugging](systematic-debugging/SKILL.md) | Diagnosis before a repair; incident management and runtime containment retain their owners |
| Is this customer problem worth further investment? | [product-discovery](product-discovery/SKILL.md) | External problem evidence before requirements; enthusiasm is not validation |
| Audit the architecture of an existing codebase | [software-architecture-analysis](software-architecture-analysis/SKILL.md) | Map observed behavior, constraints, and evidence gaps |
| Design a system or review a proposed target architecture | [software-architecture](software-architecture/SKILL.md) | Compare design options against drivers, constraints, and failure modes |
| Record a consequential architecture decision | [adr-authoring](adr-authoring/SKILL.md) | Preserve alternatives, rationale, approval, and how to check the decision |
| Plan an approved migration | [migration-engineering](migration-engineering/SKILL.md) | Define coexistence, cutover, reconciliation, and recovery |
| Set product direction or choose the next product decision | [product-strategy](product-strategy/SKILL.md) / [product-methodology](product-methodology/SKILL.md) | Strategy versus tactical scope and priorities |
| Support founder operations or an executive operating rhythm | [chief-of-staff-methodology](chief-of-staff-methodology/SKILL.md) | Prepare and coordinate decisions; the accountable human decides |
| Design repeatable business operations and handoffs | [operational-design](operational-design/SKILL.md) | Business process design; software delivery and financial models keep separate owners |
| May this agent act? | [ai-governance](ai-governance/SKILL.md) | Scoped earned-autonomy decision, then runtime enforcement |
| May this capability enter our environment? | [ai-governance](ai-governance/SKILL.md) | Capability admission is separate from an agent's runtime authority |
| Should we scale this AI pilot? | [ai-operating-economics](ai-operating-economics/SKILL.md) | Outcomes, full intervention costs, uncertainty and governance; adoption can be constrained or stopped |
| Grill this specification or proposal | [product-discovery](product-discovery/SKILL.md) | Read the draft, ask one consequential question, preserve unresolved evidence |
| Why did this agent fail, and may it resume? | [agent-trust routes](references/agent-trust-routes.md#failure-and-resumption) | Diagnosis, containment, incident evidence and renewed authority are separate decisions |
| Can the agent weaken its own controls? | [agent-trust routes](references/agent-trust-routes.md#protected-controls) | Protect supervisory assets and independently verify current control state |
| Can humans supervise this volume of agent work? | [agent-trust routes](references/agent-trust-routes.md#supervisory-capacity) | Assess workload, review capacity and reserved decisions; no validated new bundle is implied |

### Architecture handoff example

Suppose a team wants to change how it exports customer reports. If the customer
problem is unsettled, product discovery first establishes who needs the change,
what they need, and what evidence supports it. With an agreed problem and
constraints, start at the first applicable architecture step:

1. **Audit the current system.** Cite the export handler, job configuration,
   and retry tests to establish which requests run inline, which writes can
   repeat, and what remains unknown. Skip this step for a greenfield design
   unless existing integrations or operating constraints affect it.
2. **Design the target.** Carry that baseline and the required export latency
   into a comparison of inline processing and queued jobs. Record the trade-offs
   in response time, duplicate handling, and operational burden.
3. **Record the decision.** If the decision owner approves queued jobs, capture
   the rationale, rejected option, and retry behavior to verify in the ADR.
4. **Plan the approved migration.** Use the ADR and baseline to plan a limited
   rollout, reconcile completed exports, and specify when to restore the
   previous route. If the team already has an approved design, start here.

For broader technology lifecycle routing, use [Magnus Mode](magnus-mode/SKILL.md)
by explicit request.

## Skills

### [actuarial-risk-modeling](actuarial-risk-modeling/SKILL.md)

Expert statistical modeling for insurance, actuarial, and financial-risk decisions, including regression, GLMs, claims, forecasting, calibration, tail risk, and model governance.

### [adr-authoring](adr-authoring/SKILL.md)

Preserve the reasoning behind consequential architecture choices so later contributors can understand, revisit, or supersede them responsibly.


### [agent-council](agent-council/SKILL.md)

Multi-agent structured debate system — spawn a panel of expert agents to debate any question with convergence-aware iteration. Produces a decision landscape with confidence diagnostics, shared risks, remaining disagreements, and a principal's path narrative. Ships as a pip-installable Python package built on PydanticAI + PydanticGraph. `pip install pydantic-ai && pip install agent-council` and one API key to run your first debate.

### [agent-evals-and-observability](agent-evals-and-observability/SKILL.md)

Design and review framework-neutral AI-agent evaluations, trajectory evidence, risk-tiered release gates, and privacy-aware observability. Covers datasets, grader calibration, statistical comparisons, incident-to-case learning, optional OpenTelemetry interoperability, and templates for durable evidence.

### [agent-production-operations](agent-production-operations/SKILL.md)

Operate an evaluated agent with tools and authority in production through a runtime control plane covering versioning, staged rollout, fallback, cost and latency budgets, tool health, human escalation, disablement, and trace-to-eval feedback.

### [agent-skills](agent-skills/SKILL.md)

Reference for the Agent Skills open format itself — directory structure, frontmatter schema, naming conventions, and progressive disclosure model. Use this meta-skill when creating or reviewing any other skill in this repository.

### [agile](agile/SKILL.md)

Plan, coach, and improve Agile software delivery. Apply the Agile Manifesto, choose among Scrum, Lean, Kanban, Shape Up, and Extreme Programming practices, launch teams, design AI-assisted product pods, facilitate reviews and retrospectives, forecast releases, and coordinate across teams. Includes practical templates and a tested delivery snapshot calculator.

### [ai-governance](ai-governance/SKILL.md)

Design and operate an organization's AI governance system: governance principles, operating models and decision rights, risk frameworks, lifecycle gates, and fairness, transparency, privacy, security, regulatory, and board-oversight controls. Use when standing up or maturing a governance program, tiering use-case risk, reviewing an LLM or agent system for governance and safety gaps, mapping a regulation to a compliance plan, or preparing board reporting. Do not use for legal interpretation (route to legal-strategy), data-governance mechanics (data-architect/data-engineering), or implementing application security (secure-software-engineering).

### [ai-operating-economics](ai-operating-economics/SKILL.md)

Decide whether an AI-enabled workflow should be adopted, scaled, constrained, redesigned, or retired by connecting workflow outcomes, worker or user effects, quality guardrails, full operating cost, telemetry, uncertainty, and accountable governance. Routes detailed financial, statistical, analytics, evaluation, runtime, governance, and launch work to the owning specialist skills.

### [amazon-memo](amazon-memo/SKILL.md)

Choose, draft, and revise Amazon-style narrative decision memos, PR/FAQs, and shorter briefs. Includes evidence-led reasoning, practical human-readability revision, reading meetings, and adaptations that respect independent written cultures.

### [analog-occultism](analog-occultism/SKILL.md)

Create subject-neutral images and videos in an analog occultism / industrial CRT noir aesthetic: near-monochrome archival technical atmosphere, severe low-key lighting, tactile signal degradation, industrial geometry, and quiet unresolved tension. Not for colorful cyberpunk, glossy advertising, conventional horror, or clean digital renders.

### [anydoc](anydoc/SKILL.md)

Convert Word, PowerPoint, Excel, OpenDocument, RTF, EPUB, CSV, and text-based PDF documents to GitHub-Flavored Markdown locally with the Any Doc CLI. Use when a task needs the contents of an office document, spreadsheet, presentation, ebook, or PDF you cannot read directly. Do not use for generating, editing, or validating documents, for ebook packaging, or for OCR of scanned or image-only PDFs.

### [api-design-and-evolution](api-design-and-evolution/SKILL.md)

Design, govern, document, review, and evolve consumer-facing HTTP, GraphQL, RPC, event, webhook, and streaming interfaces. Covers consumer jobs, domain semantics, API landscapes, ownership, lifecycle, topology, contracts, failure behavior, compatibility, deprecation, migration, and deployed-boundary verification. Do not use for product discovery, platform operations, full security assessment, ADR authoring, or delivery gates.

### [artifact-pyramids](artifact-pyramids/SKILL.md)

Structure durable research work so people and agents can start with conclusions, then inspect the analysis and underlying evidence only when needed.

### [ascii-city-engine](ascii-city-engine/SKILL.md)

Build portable, first-person colored ASCII city engines and small GIS-derived city packs. Covers terrain-following pedestrian physics, raycast-to-character-grid rendering, a pluggable city-provider JSON contract with an offline validator, reproducible public-GIS ingestion, and a committed downtown Raleigh sample pack. Not for WebGL/3D games, multi-level interiors, or committing full-resolution GIS archives.

### [autogen](autogen/SKILL.md)

An expert-level skill for building **conversational multi-agent systems** with Microsoft's AutoGen framework. Unlike graph-based or role-based orchestration, AutoGen uses **agent-to-agent conversations** as the orchestration primitive.

### [backend-engineering](backend-engineering/SKILL.md)

Design and implement backend services and APIs — REST, gRPC, GraphQL endpoint patterns, clean/hexagonal/layered services, event-driven handlers, outbox/inbox delivery, migration coexistence, database access, integrations, errors, and service-level testing. Language agnostic; routes API contracts, decomposition strategy, cross-system migration, data engineering, and platform provisioning to their owners.

### [binary-analysis](binary-analysis/SKILL.md)

Plan static PE, ELF, Mach-O, and firmware investigations with a deterministic CLI. Live Ghidra operations are currently unimplemented and fail explicitly; project administration and dependency diagnostics are available. Fixture-derived results are not evidence about a supplied binary.

### [bmad](bmad/SKILL.md)

Run the BMad method (Breakthrough Method of Agile AI-Driven Development) as a harness-agnostic control-plane protocol: compress human intent into a five-field contract, classify work as direct/bounded/initiative and route to the smallest safe path, carry decisions in durable artifacts, review as triage, route failure to the layer where ambiguity entered, and gate autonomy on observable acceptance with machine-readable status. Use for intent capture, bounded implementation, review, and resumability in any agent harness.

### [brand-designer](brand-designer/SKILL.md)

Create comprehensive brand identity documentation for any brand. Guides you through documenting strategy, visual identity (logo, color, typography, imagery), voice and tone, application guidelines, governance, and asset inventory. Produces markdown specs, compiled brand books, and brand-compliant images via reference-image-aware generation. Ships 7 templates, a brand-book CLI for validation/compilation, and a generate script for brand card and mockup imagery.

### [c4-diagramming](c4-diagramming/SKILL.md)

Make system boundaries, responsibilities, and relationships legible at the architectural level appropriate to the reader.

### [camera-hacking](camera-hacking/SKILL.md)

Investigate, reverse-engineer, develop and validate digital-camera extensions and interoperability. Includes source-bound references across 43 manufacturer families, detailed Fujifilm X and Ricoh GR maps, experiment/recovery guidance and assessment templates. Distinguishes offline evidence from verified camera behavior.

### [capacity-and-cost-engineering](capacity-and-cost-engineering/SKILL.md)

Model technical capacity, unit cost, and budget constraints connected to demand, performance, and reliability decisions. Covers growth forecasting, peak sizing, degraded-mode capacity, multi-tenant demand distributions and skew, pooled/siloed headroom, tier-linked admission and fairness evidence, tenant-variable unit cost, budget/quota controls, representative load/soak evidence, and SLO-cost tradeoff records. Routes SaaS architecture, security, financial outcomes, infrastructure implementation, SRE, analytics, and general architecture to their specialist owners. Ships focused references, six fillable templates, and ten evals.

### [chief-of-staff-methodology](chief-of-staff-methodology/SKILL.md)

Support chief of staff (CoS), executive operations, and founder operations: decision support, operating rhythm, strategic attention, briefing, information triage, and institutional memory for solo operators or organizations. Preserve accountable human authority and route meetings, org design, business processes, and authorized task changes to their owners.

### [cli-builder](cli-builder/SKILL.md)

Build and refactor CLI tools for AI agent consumption. 10 universal patterns (non-interactive, `--json`, `--dry-run`, idempotent, lazy auth, progressive help), an agent-compatibility test suite, a Python API client pattern, and a bash scaffold template. Principles grounded in real failures from building 15+ agent-facing CLIs.

### [cncf-landscape](cncf-landscape/SKILL.md)

Discover and compare cloud-native technologies from the live CNCF Landscape API, then turn the evidence into a constraint-aware shortlist with trade-offs, unknowns, and a bounded validation plan. Ships a stdlib-only query CLI, API caveats, a decision framework, an output template, and six evals.

### [code-review](code-review/SKILL.md)

Review a change for correctness, security, maintainability, and test adequacy, and reach a verdict the evidence supports. Covers scoping and attention budgets, risk tiers, a 13-class defect taxonomy, severity-labeled comments, verdict and residual-risk records, AI-authored and AI-reviewed changes, and review metrics that resist gaming. Grounded in Google's engineering practices, the Microsoft and Google review studies, and recent AI-review deployments. Ships a read-only diff-scope tool with test mapping and risk flags, a review-record checker, five fillable templates, and eleven evals.

### [color-management](color-management/SKILL.md)

Expert-level ICC profile color management for open-source workflows. Covers color science fundamentals (CIELAB, xyY, chromaticity), working space selection (sRGB, ProPhotoRGB, ACEScg, Rec.2020), ICC profile operations (convert, assign, extract, embed), gamut analysis, sRGB variant comparison, and color difference (dE) computation. Ships 6 Python scripts that wrap ImageMagick, ArgyllCMS, Exiftool, and LittleCMS; 5 reference files covering overview, operations, tool commands, working space data, and a full glossary. Distilled from Elle Stone's ninedegreesbelow.com and Bruce Lindbloom's color science resources.

### [community-guides](community-guides/SKILL.md)

Create, adapt, and revise practical community guides with local evidence, participant activities and worksheets, facilitator instructions, and maintenance plans. Supports short workshops and longer programs, with an original apartment-community example, an offline consistency checker, and eight output-quality eval scenarios.

### [compliance](compliance/SKILL.md)

Triage buyer questionnaires and overlapping obligations, compare evidence by scope and period, and assign open questions to reviewers.

### [compliance-ccpa](compliance-ccpa/SKILL.md)

Prepare a California notice, rights and advertising partner matrix for California CCPA and CPRA.

### [compliance-cmmc](compliance-cmmc/SKILL.md)

Prepare a level, assessment, affirmation and supplier obligations register for CMMC acquisition readiness.

### [compliance-cyber-essentials](compliance-cyber-essentials/SKILL.md)

Prepare a scope statement, questionnaire evidence pack and Plus preparation plan for UK Cyber Essentials.

### [compliance-dora](compliance-dora/SKILL.md)

Prepare an ICT register, contract gap review and incident reporting plan for EU DORA operational resilience.

### [compliance-eu-ai-act](compliance-eu-ai-act/SKILL.md)

Prepare an operator classification, obligation map and monitoring file for EU AI Act.

### [compliance-eu-cra](compliance-eu-cra/SKILL.md)

Prepare a product file, conformity route and vulnerability handling register for EU Cyber Resilience Act.

### [compliance-fedramp](compliance-fedramp/SKILL.md)

Prepare a certification path decision, package inventory and monitoring plan for FedRAMP cloud service.

### [compliance-gdpr](compliance-gdpr/SKILL.md)

Prepare a purpose register and rights, DPIA and transfer decision record for EU GDPR processing.

### [compliance-glba](compliance-glba/SKILL.md)

Prepare a scope memo, safeguards program and notification checklist for FTC GLBA Safeguards Rule.

### [compliance-hipaa](compliance-hipaa/SKILL.md)

Prepare a role map, agreement gap list and incident review for US HIPAA applicability.

### [compliance-iso22301](compliance-iso22301/SKILL.md)

Prepare a business impact analysis, continuity strategy and exercise record for ISO 22301 business continuity.

### [compliance-iso27001](compliance-iso27001/SKILL.md)

Compare certificate scope with actual services and prepare an ISMS treatment plan, Statement of Applicability and internal audit packet.

### [compliance-iso42001](compliance-iso42001/SKILL.md)

Prepare an AIMS scope, impact assessment and audit file for ISO/IEC 42001 AI management.

### [compliance-iso9001](compliance-iso9001/SKILL.md)

Prepare a QMS process map and corrective action record for ISO 9001 quality management.

### [compliance-nis2](compliance-nis2/SKILL.md)

Prepare a national scope dossier and incident decision tree for EU NIS2 national applicability.

### [compliance-nist-800-171](compliance-nist-800-171/SKILL.md)

Prepare a system security plan and objective evidence register for NIST SP 800-171 contract readiness.

### [compliance-nist-csf](compliance-nist-csf/SKILL.md)

Prepare current and target organizational profiles with an improvement plan for NIST CSF 2.0.

### [compliance-pcidss](compliance-pcidss/SKILL.md)

Prepare a payment boundary diagram and validation responsibility matrix for PCI DSS validation.

### [compliance-soc1](compliance-soc1/SKILL.md)

Prepare a service control objective map and user auditor handoff for SOC 1 financial reporting controls.

### [compliance-soc2](compliance-soc2/SKILL.md)

Prepare a SOC 2 system description, evidence tests and CPA requests for a defined service and period.

### [compliance-sox](compliance-sox/SKILL.md)

Prepare an ICFR risk-control matrix and deficiency escalation record for US SOX financial reporting.

### [conditional-customer-success](conditional-customer-success/SKILL.md)

A conditional skill for products with recurring human relationships — success plans, health evidence, renewal and expansion signals, QBRs, escalation, and closed-loop Voice of Customer. Declines to load for products without accounts, renewals, QBRs, or a customer-success team (internal tools, transactional products, public services without account-based engagement). Provides four product-model adaptations (B2B subscription, transactional, public-service, internal product), reference material on privacy and human-judgment boundaries, and four templates (applicability decision, success plan, health/risk record, escalation and feedback closure).

### [confluence-cli](confluence-cli/SKILL.md)

Atlassian Confluence from the terminal. List spaces, browse pages, view content with body extraction, search with CQL, and create pages. Same API token as Jira.

### [constrained-optimization](constrained-optimization/SKILL.md)

Formulate and evaluate constrained allocation, routing and scheduling decisions with explicit feasibility, objective units, exact or heuristic baselines, repeatable comparisons and honest solver-status evidence.

### [copy-editor](copy-editor/SKILL.md)

Copyedit text for correctness, consistency, clarity and faithful meaning across publishing contexts. Includes intervention judgment, author queries, style sheets, protected technical material, coordinated editing passes and reusable handoff templates.

### [crewai](crewai/SKILL.md)

An expert-level skill for building **role-based multi-agent teams** with CrewAI. Agents are defined as Roles with Goals and Backstories; crews are composed with sequential or hierarchical workflows.

### [crm](crm/SKILL.md)

Operate HubSpot CRM from the terminal: list and search contact records, view deal pipeline stages, and move deals between stages with confirmation. Ships a bounded stdlib CLI (contacts list/get/search, deals list/update-stage, pipelines list) with `--json`, `--limit`, and a `--dry-run`/`--yes` mutation gate for stage changes.

### [crowdsec](crowdsec/SKILL.md)

Deploy, configure, and manage CrowdSec — the open-source, collaborative IPS/IDPS/WAF. Covers Security Engine installation (Linux, Docker), cscli hub management, remediation components (firewall, Traefik, Nginx), AppSec WAF, profiles, notifications, blocklists, CTI, metrics, and production best practices. Ships 7 reference files for deep dives into config, AppSec, Docker, Traefik integration, database backends, hub collections, and troubleshooting.

### [cryptpad](cryptpad/SKILL.md)

Integrate CryptPad encrypted collaborative editors with explicit storage and session-key ownership. Includes public instance discovery, secret-safe link inspection, browser callback templates, and operational diagnostics.

### [cyberpunk](cyberpunk/SKILL.md)

Create or analyze original settings, scenes, world operations, and image direction through the material, social, and human-scale logic of William Gibson’s Sprawl fiction. Distinguishes canon, inference, and original adaptation; does not imitate Gibson’s prose or continue named canon.

### [daily-life-discovery](daily-life-discovery/SKILL.md)

Guide a consent-based conversation that helps people discover how an AI agent could improve their day-to-day life, then match those needs to verified capabilities, reusable skills, and focused platform CLIs.

### [data-architect](data-architect/SKILL.md)

Act as a virtual data architect. Discover data assets, assess maturity, evaluate platforms, design architectures, establish governance, and create migration plans. Covers modern data patterns (data mesh, data lakehouse, streaming, real-time analytics) with vendor evaluation frameworks and maturity models.

### [data-cleaning](data-cleaning/SKILL.md)

Clean, profile, validate, reshape, and document messy data through an evidence-first, reproducible workflow with reusable plans, contracts, reports, and a dependency-free profiler.

### [data-engineering](data-engineering/SKILL.md)

Design and operate data infrastructure — database operations (vector, relational, graph, time-series), ETL/ELT pipeline design (dbt patterns, incremental loading), SQL analytical patterns, data quality monitoring, schema migration, and storage infrastructure management. Do not use for statistical analysis or ML model development.

### [data-scientist](data-scientist/SKILL.md)

PhD-level expertise in data science, statistics, and machine learning. Rigorous statistical methodology, experimental design, causal inference, Bayesian analysis, model selection and diagnostics, and research-grade communication. Ships five analysis scripts (power analysis, assumption diagnostics, model comparison, effect size calculator, experimental design generator) with Python + R dual-language support.

### [de-spin](de-spin/SKILL.md)

Analyze propaganda, spin, selective framing, deceptive marketing, and AI-generated persuasion by tracing claims to evidence and separating literal truth from implied conclusions. Produces a calibrated assessment of what is true, false, misleading, complicated, unsupported, or unknown, with an evidence ledger and a decision-safe next step.

### [digital-twin](digital-twin/SKILL.md)

Design and operate trustworthy digital twins and federated twin universes for software systems, engineering processes, infrastructure, agentic software factories, and cyber-physical operations. Covers architecture, synchronization, provenance, simulation, VVUQ, twin health, authority, governance, lifecycle, and decommissioning. Do not use for ordinary dashboards, static dependency graphs, or one named infrastructure tool without a twin-specific feedback loop.

### [docker-compose](docker-compose/SKILL.md)
Define, run, debug, and harden multi-container applications with Docker Compose. Covers the Compose Specification, lifecycle and healthchecks, service networking, volumes, secrets, profiles, interpolation, overrides, Compose Watch, CI, production patterns, and troubleshooting. Includes optional GitOps adoption, Doco-CD, multi-host recovery and read-only deployment checks.

### [documents](documents/SKILL.md)
Generate, inspect, validate, and fix PDF, Word (.docx), Excel (.xlsx), and PowerPoint (.pptx) documents through one shared workflow (scope, content model, template, render, validate, deliver) with per-format references, generation templates, and a stdlib validation script that performs structural sanity plus a render check with graceful degradation when no renderer is installed.
### [dsm5](dsm5/SKILL.md)
Assess and explain mental health and neurocognitive questions against DSM-5-TR diagnostic criteria, and guide evidence-based conversations for clinicians, patients, and family members. Use for symptoms, possible conditions, differential diagnoses, criteria, prevalence, and specifiers — not for formal diagnosis, treatment decisions, crisis intervention, or legal/insurance determinations.
### [dspy](dspy/SKILL.md)

An expert-level skill for **programmatic prompt optimization** with Stanford's DSPy framework. You write Python programs with typed signatures; DSPy optimizes the prompts automatically. This is the framework for prompt engineering that doesn't feel like engineering.

### [hardware-product-development](hardware-product-development/SKILL.md)

Decide when a prototype is ready for tooling, pilot production or ramp. Connect physical revisions to factory tests, firmware compatibility and field support.

### [manufacturing-sourcing](manufacturing-sourcing/SKILL.md)

Compare factory offers, inspection terms and cash exposure with reusable RFQs and an offline landed-cost calculator.

### [electronics](electronics/SKILL.md)

Design, review and troubleshoot electronic circuits with component evidence, worst-case calculations, interface contracts and staged bench verification. Includes detailed references and reusable design, calibration, measurement and fault-isolation templates.

### [email](email/SKILL.md)

Send and diagnose transactional email through Twilio SendGrid: send with `--dry-run`/`--yes` confirmation, check deliverability (bounces and spam reports), and verify Signed Event Webhook signatures with a self-contained ECDSA P-256 verifier. Ships a bounded stdlib CLI with `--json` and `--limit`.

### [enterprise-architecture](enterprise-architecture/SKILL.md)

Connect enterprise outcomes to capabilities, value streams, application and information portfolios, operating models, decision rights, and feasible transition architectures. Keeps system design, organization design, product roadmaps, technology posture, and corporate strategy with their neighboring owners.

### [epub](epub/SKILL.md)

EPUB file format expert — read, write, edit, convert, and repair EPUB2/EPUB3 ebooks.
Ten CLI scripts: structure inspection, text extraction, knowledge extraction (LLM mode
via env vars), scaffold creation, surgical editing, image extraction, batch processing,
EPUB2→3 conversion, repair, and validation. Eight reference files covering format
internals, Python libraries, spec/validation, tutorials, capability discovery,
fixed-layout, accessibility, and media overlays. Portable across any AgentSkills harness.

### [esp32-development](esp32-development/SKILL.md)

Build, configure, flash, test, debug, and recover complete ESP32 systems across ESP-IDF C/C++, Arduino/PlatformIO, MicroPython, CircuitPython, ESPHome, Zephyr, Rust, and NuttX. Covers board and pin identification, electrical safety, sensors, actuators, buses, networking, sleep, OTA, production security, native command-line tools, and evidence-first troubleshooting. Ships focused references, safe bring-up templates, a non-mutating host preflight, and safety evals.

### [ffmpeg](ffmpeg/SKILL.md)

Expert FFmpeg command-line guidance for inspecting, remuxing, transcoding, filtering, combining, streaming, and troubleshooting media with explicit mappings, build-aware assumptions, and post-run verification.

### [financial-modeling](financial-modeling/SKILL.md)

Build and review assumptions-led financial models, unit economics, pricing, fundraising scenarios, and SaaS operating metrics.

### [fireflies](fireflies/SKILL.md)

Fireflies.ai meeting intelligence from the terminal. Query transcripts, summaries, analytics, AskFred, and workspace data through source-faithful GraphQL documents; safely preview confirmed mutations and verify Webhooks V2 signatures locally.

### [flaresolverr](flaresolverr/SKILL.md)

Check a private FlareSolverr service, make authorized browser-backed requests and manage sessions. Includes the former flaresolverr-cli skill.

### [forgejo-cli](forgejo-cli/SKILL.md)

Safe Forgejo API v1 CLI for issues, pull requests, repositories, file contents, metadata, webhooks, and user settings. Includes a guarded generic `/api/v1/` route for version-specific endpoints such as Actions and admin APIs.

### [forward-deployed-engineering](forward-deployed-engineering/SKILL.md)

Carry an embedded technical engagement from an ambiguous need to an adopted, measurable capability and a deliberate generalization decision across discovery, build, deployment, adoption, and field learning.

### [fpga-development](fpga-development/SKILL.md)

Design and verify FPGA logic with RTL contracts, arithmetic analysis, self-checking simulation, clock/reset and CDC review, timing constraints and reproducible release evidence. Includes dense references, engineering templates and an original executable ready/valid buffer fixture.

### [frontend-engineering](frontend-engineering/SKILL.md)

Build and maintain web frontends — component architecture, state management, API integration, responsive layout, client-side performance, and frontend testing patterns. Framework agnostic, focused on web frontend implementation. Do not use for backend service implementation, data engineering, or platform infrastructure work.

### [gap-analysis](gap-analysis/SKILL.md)

Conduct evidence-based gap analyses that compare a defined current state with a justified target state, characterize uncertainty and causes, prioritize action, and produce traceable registers, roadmaps, and decision records.

### [genius-life](genius-life/SKILL.md)

Guide a person in cultivating creativity in their own work and life: open conversational sessions on creative blocks, habits, environment, motivation, and resilience, or structured development of a concrete project or fledgling idea through a five-phase practice. Do not use for therapy or clinical support, general life coaching, product or stakeholder discovery, or as a study guide for a book.

### [ghost](ghost/SKILL.md)

Ghost CMS from the terminal. Manage posts and pages, list tags, and check site info. Admin API key from Ghost Integrations. JWT authentication handled automatically.

### [github-runner](github-runner/SKILL.md)

Deploy, manage, and troubleshoot self-hosted GitHub Actions runners. Covers systemd, Docker, Kubernetes (ARC), and Scale Set Client deployments.

### [go-to-market](go-to-market/SKILL.md)

CMO methodology — positioning and messaging frameworks (April Dunford's positioning, message hierarchy), customer acquisition strategy (paid, organic, PLG, SLG), brand architecture (brand house vs house of brands), growth modeling (CAC/LTV by channel, cohort analysis), market entry strategy (beachhead, land-and-expand), competitive response (pricing wars, feature races, brand defense).

### [grafana](grafana/SKILL.md)

Operate Grafana OSS, Enterprise, and Cloud with version-aware discovery, decision-oriented dashboards, end-to-end alert routing, explicit as-code ownership, evidence-led troubleshooting, and guarded security or production changes.

### [gutenberg](gutenberg/SKILL.md)

Search, download, and extract public-domain books from Project Gutenberg. Look up books by ID or keyword via gutendex, download plain-text and EPUB editions, strip licensing boilerplate, and classify fiction vs non-fiction. Ships a portable Python CLI with zero external dependencies.

### [harness-engineering](harness-engineering/SKILL.md)

Design, build, diagnose, and evolve agent harnesses across instructions, tools, environments, durable state, context, verification, recovery, and bounded loops. Ships safe scaffolding, structural audits, explicit check execution, and evidence-based improvement patterns.

### [haystack](haystack/SKILL.md)

An expert-level skill for building **production search and NLP pipelines** with Haystack. Pipelines are validated DAGs with typed components and explicit connections.

### [houseplants](houseplants/SKILL.md)

Choose indoor plants for your space, establish a care routine, diagnose problems, propagate healthy stock, and build terrariums. Includes guides for indoor herbs and specialist plants, reusable care templates, and calculators for light, potting mix, and observed dry-down.

### [hugo-theme](hugo-theme/SKILL.md)

Build, customize, and debug advanced Hugo CMS themes. Covers template architecture, asset pipeline (Hugo Pipes, Tailwind CSS, PostCSS, images), shortcodes and render hooks, page bundles and content adapters, Hugo Modules, performance optimization, SEO/structured data, design/UX/accessibility, custom output formats, and CI/CD. Ships 7 reference files covering each topic area.

### [implementation-planning](implementation-planning/SKILL.md)

Turn an approved requirement or specification into an executable, dependency-aware delivery plan. Covers work breakdown into vertical slices, dependency mapping with critical-path analysis, ownership assignment, sequencing and parallelism, staged rollout strategy with rollback paths, and verification traceability against the original requirement. Supports cross-team, cross-repository, data migration, and staged-rollout scenarios. Does not plan unapproved work — entry gate enforces prerequisite approval.

### [incident-learning](incident-learning/SKILL.md)

Convert operational incident and near-miss evidence into verified, owned improvements across product, code, tests, evals, operations, and governance. Separates observed facts from causal hypotheses and unresolved uncertainty; maps escaped-from gaps (requirements, monitoring, authority, migration, adoption); assigns domain-specific follow-up work with owners and verification methods; and requires evidence of the implemented change — not just tickets — for closure. Routes implementation to SRE, QA, verification, agent evals, product lifecycle learning, implementation planning, resilience-and-recovery, and production-readiness. Ships 4 references (discovery brief, evidence/inference taxonomy, escaped-from analysis, follow-up domains, verification and closure), 4 templates (incident-learning record, causal/evidence ledger, follow-up work map, verification and closure record), and 5 evals.

### [infographic](infographic/SKILL.md)

Create source-grounded visual explanations for any audience. Separates information structure from fourteen distinct visual treatments, with capability-aware rendering, exact data/text checks, accessibility, and final polish. Includes adaptable briefs, composition prompts, and behavioral evals.

### [jellyfin](jellyfin/SKILL.md)

Jellyfin media server from the terminal. Log in as a user or use an API key, check server info, browse recently added and library contents, search and inspect media, walk series/seasons/episodes, see next-up episodes, and view statistics — with MediaBrowser auth, user-id scoping, and response-shape quirks documented.

### [jira](jira/SKILL.md)

Atlassian Jira from the terminal. Search issues with JQL, view details, create issues, add comments, count matches, list projects, and transition status. Includes a full JQL reference (functions, history predicates, date expressions) plus REST auth/pagination guidance. API token from id.atlassian.com.

### [job-interview-coaching](job-interview-coaching/SKILL.md)

Prepare for job interviews, review transcripts, practise with interactive mock interviews, and design fair, evidence-based interviews as a hiring practitioner. Adapts to occupation, responsibility level, and assessment format.

### [kanban-guru](kanban-guru/SKILL.md)

A virtual Kanban expert for engineering teams. Diagnose flow problems, design board configurations, calibrate WIP limits, establish service level expectations, set up multi-portfolio operating models, and navigate Scrum-to-Kanban transitions. Covers all seven cadences, classes of service, Little's Law, flow metrics, and the full practitioner's playbook with rich reference material.

### [kubernetes](kubernetes/SKILL.md)

Operate and troubleshoot Kubernetes safely across upstream Kubernetes, k3s, RKE2, MicroK8s, k0s, Talos, OpenShift/OKD, kind, Minikube, Rancher, EKS, AKS, and GKE. Covers workloads, APIs, version skew, networking, storage, scheduling, autoscaling, security, policy, backups, upgrades, observability, and evidence-first diagnosis. Ships the agent-first `k8s-cli` wrapper, diagnostic scripts, templates, and dated source references.

### [langchain](langchain/SKILL.md)

An expert-level skill for building LLM-powered applications with LangChain — the most widely adopted LLM orchestration framework. LCEL chains, RAG pipelines, agents, LangSmith observability, and LangServe deployment.

### [langgraph](langgraph/SKILL.md)

Build multi-agent AI systems with LangGraph — the low-level orchestration framework for stateful, graph-based agent workflows using directed graphs. Covers all major patterns: supervisor (centralized routing node, ~94% accuracy), swarm (direct agent-to-agent handoffs, ~40% fewer LLM calls), and hierarchical teams (subgraph composition with nested state). Includes state management (checkpointers/stores), persistence, production debugging, and evaluation methodology. Ships 3 Python scripts (supervisor scaffold, swarm scaffold, eval generator), 3 runnable templates, and 8 reference files covering architecture, each pattern in depth, evals, production failures, and troubleshooting.

### [lastfm](lastfm/SKILL.md)

Last.fm music data API from the terminal. Lookup user listening history, get artist/album/track metadata, discover similar music via collaborative filtering, explore global and per-country charts, search, manage tags, and scrobble listening events. API key from last.fm/api/account/create (free). Includes a music discovery pipeline for turning liked tracks into recommendations.

### [legal-strategy](legal-strategy/SKILL.md)

CLO/General Counsel methodology — regulatory landscape analysis (GDPR, CCPA, AI Act, sector-specific), IP strategy (patent, trademark, trade secret, open source licensing), contract risk assessment (indemnification, liability caps, force majeure), data privacy frameworks (privacy-by-design, DPIAs, data mapping), corporate governance (board responsibilities, fiduciary duties, shareholder rights), employment law (classification, IP assignment, non-competes).

### [life-coach](life-coach/SKILL.md)

Guide bounded, user-led coaching for adult nonclinical goals, decisions, transitions, habits, ambivalence, accountability, and progress review. Keeps choices with the person, routes direct requests and specialist needs correctly, and includes expert references, original templates, safety and anti-dependency boundaries, deployment controls, and a capability-contract validator.

### [linear](linear/SKILL.md)

Work with Linear teams, projects, cycles, issues, comments, workflow transitions, and documents using a small, dependency-free GraphQL CLI with bounded reads, dry-run previews, and focused reference guidance.

### [litellm](litellm/SKILL.md)

Operate, configure, secure, and troubleshoot the LiteLLM AI gateway (proxy) and Python SDK: one OpenAI-compatible config routing to 100+ providers, model lists and load-balanced groups, virtual keys/teams/budgets/rate limits, caching and guardrails, observability and spend, deployment and public-facing hardening, and evidence-led failure diagnosis. Ships a read-only `litellm-health` probe (`--json`), proxy-config and deployment record templates, 9 dated references, tests, and 6 evals. Routes engine selection to ml-engineering and single-engine operation to vllm/llama-cpp.

### [llama-cpp](llama-cpp/SKILL.md)

Operate llama.cpp from hardware-aware installation and GGUF selection through verified local inference, OpenAI-compatible serving, reproducible tuning, multi-GPU operation, and evidence-led troubleshooting. Uses dated upstream sources, operation and benchmark templates, and six output-quality eval cases without adding a wrapper CLI.

### [llamaindex](llamaindex/SKILL.md)

An expert-level skill for building LLM applications over your data with LlamaIndex. RAG pipelines, multi-agent orchestration, event-driven workflows, knowledge graph construction, and production deployment.

### [magnus-mode](magnus-mode/SKILL.md)

Explicitly assess where a technology project stands, identify missing prerequisites, and route to the relevant discovery, planning, delivery, or operations skill.

### [managing-editor](managing-editor/SKILL.md)

Coordinate editorial work from intake through publication across news, books, journals, magazines, digital content, and organizational publishing. Includes decision-right mapping, quality and correction workflows, contributor communication, bounded subagent delegation, and reusable planning and release templates.

### [meetings](meetings/SKILL.md)

Plan purposeful meetings, relationship-sensitive one-on-ones and invitees; establish decision processes, facilitate discussion, review recurring meetings and follow agreed work. Offers accessibility options to everyone, retains stated preferences through authorized private memory, and preserves decisions, dissent and proportionate organizer follow-up. Distinguishes proposals from commitments and preserves normal authorization for invitations, notes and task writes.

### [mermaid-diagrams](mermaid-diagrams/SKILL.md)

Create maintainable diagrams that render reliably in the documentation surfaces where readers actually encounter them.

### [meshcore](meshcore/SKILL.md)

Set up and troubleshoot MeshCore networks, select firmware by role and release, develop sensor nodes, and integrate on-air or host protocols. Covers Companion packet capture, MQTT publishing, and CoreScope. Existing users can follow the [skill migration guide](meshcore/references/skill-migration.md).

### [migration-engineering](migration-engineering/SKILL.md)

Plan and execute safe cross-system migrations, including service extraction from monoliths, with compatibility windows, dual-running, backfills, reconciliation, cutover, deprecation, and cleanup. Distinguishes rollback, roll-forward, restore, and irreversible recovery paths. Routes implementation to API, data, platform, release, and SRE specialists, while leaving decomposition decisions to the architecture owner.

### [ml-engineering](ml-engineering/SKILL.md)

Machine learning engineering methodology — model training, fine-tuning (LoRA/QLoRA), evaluation, quantization, deployment, and MLOps pipeline design. Grounded in practical engineering patterns for production ML systems.

### [mobile-development](mobile-development/SKILL.md)

Build, test, sign, and ship mobile apps across iOS, Android, Flutter, and React Native as ONE family skill with per-framework references: project scaffolding, builds and code signing, device and emulator testing, store submission (App Store/TestFlight and Google Play), app lifecycle and backgrounding, offline and sync, and mobile-specific testing. Ships 4 framework references (ios, android, flutter, react-native) and 6 evals. Routes web UI work to frontend-engineering and server-side work to backend-engineering.

### [mosquitto](mosquitto/SKILL.md)

Deploy, secure, tune, and troubleshoot Eclipse Mosquitto brokers. Covers TLS, ACLs, Dynamic Security, MQTT delivery, persistence and recovery, and bridges. Includes configuration templates and a local diagnostic probe.

### [multi-agent-coordination](multi-agent-coordination/SKILL.md)

Design and diagnose coordination across agent harnesses: decomposition and topology, owned work, distributed context, communication, integration, recovery and shared learning. Includes research and comparative lessons from OpenRig, HERDR and Block/Buzz, practical templates, and a read-only snapshot/exposure helper. Routes runtime mechanics to harness-engineering and production controls to agent-production-operations.

### [multi-tenant-saas-architecture](multi-tenant-saas-architecture/SKILL.md)

Design end-to-end multi-tenant SaaS architectures by connecting tenant semantics, control/application planes, tenancy and partitioning choices, onboarding, entitlements, metering, billing handoffs, lifecycle, restore, noisy-neighbor behavior, and tenant-aware operations. Routes security, capacity, finance, platform, API, implementation, data, migration, and privacy details to their specialist owners.

### [neckbeard](neckbeard/SKILL.md)

Evidence-driven software delivery operating model — routes a change through framing, discovery, design, implementation, review, verification, delivery, and learning, choosing the smallest *safe* intervention and proving it at the real delivery boundary. Every non-trivial run leaves an inspectable evidence ledger. Composes the specialist catalog rather than replacing it. Ships a versioned evaluation harness that measures SDLC outcomes, never LOC. Not a "10x developer" persona.

### [notion](notion/SKILL.md)

Operate Notion from the terminal: retrieve pages, query databases, search pages and databases, and update page properties with confirmation. Ships a bounded stdlib CLI (pages get/create/update, databases query, search) with `--json`, `--limit`, and a `--dry-run`/`--yes` mutation gate for creates and updates.

### [nous-branding](nous-branding/SKILL.md)

Generate images and content consistent with the Nous Research brand identity.
Ships four reference images (color palette card, official high-res mascot,
brand collage) that can be used as img2img inputs. Covers the Nous Girl
mascot specs, cyber-classical art style, texture system (risograph grain,
CRT scan lines, photocopy noise), hex-accurate color palette, and image
prompt templates for text-only and reference-image-driven workflows.

> **Cross-pollination note:** This skill was developed in parallel with [plntrprotocol/nous-branding](https://github.com/plntrprotocol/nous-branding) — a sibling project created independently, in friendship, for the same purpose. We've been learning from each other's approaches throughout development, and each repo has strengths the other doesn't. If you're using ours, go check out theirs too.

### [ontology-engineering](ontology-engineering/SKILL.md)

Resolve disputed definitions, model identity and time, align vocabularies and test semantic mappings. Includes competency questions, OWL and SHACL examples, local checks and migration worksheets.

### [open-knowledge-format](open-knowledge-format/SKILL.md)

Google's Open Knowledge Format (OKF) v0.1 — create, validate, and consume vendor-neutral AI agent knowledge bundles. Markdown files with YAML frontmatter, organized in directory hierarchies with cross-links and progressive disclosure. Ships a validation script, concept template, example bundle, and detailed references covering the spec, bundle architecture, and real-world use cases.

### [openlibrary](openlibrary/SKILL.md)

Query the Open Library catalog from the terminal: search books and authors, look up works, editions, and ISBNs, enumerate every edition of a work, read community ratings, and resolve cover-image URLs. Fully keyless public API — no API key required.

### [opensource-contributions](opensource-contributions/SKILL.md)

Comprehensive open source contribution guidance — from reading CONTRIBUTING.md and filing good bug reports through branching, committing, PR creation, and the release cycle. Covers both contributor and maintainer workflows with progressive disclosure: a concise orchestrator SKILL.md loads detailed phase references on demand. Includes a portable PR template compliance checker script. Agent disclosure template for AI-assisted contributions.

### [operational-design](operational-design/SKILL.md)

Design and improve operational processes and organizational scaling — process design, operational metrics, compliance and audit, vendor management, and team topology. Covers value stream mapping, BPMN, bottleneck analysis, scaling from 10 to 100 to 1000 people, KPI design, balanced scorecard, SOC 2, ISO 27001, GDPR readiness, RFP processes, SLA design, vendor scorecards, team topologies, Conway's Law, and Dunbar's Number. Do not use for engineering delivery, financial modeling, or technology evaluation.

### [org-design](org-design/SKILL.md)

CHRO methodology — organizational design (team topologies, span of control, reporting structures), talent strategy (make-vs-buy, skill taxonomies, succession planning), compensation frameworks (market benchmarking, equity design, leveling), culture architecture (values codification, rituals, psychological safety), organizational health metrics (eNPS, retention risk, engagement surveys), DEI strategy (inclusive design, equitable systems, belonging).

### [pace-plan](pace-plan/SKILL.md)

Build and maintain owner-approved Primary, Alternate, Contingency, and Emergency communications plans with explicit dependencies, authorities, transition triggers, check-ins, bounded exercises, troubleshooting evidence, and corrective actions. Preserves unknown local facts instead of inventing operational details or authority.

### [peertube](peertube/SKILL.md)

PeerTube federated video from the terminal. Browse videos, channels, and comment threads on any instance, search instance-local or the whole fediverse via SepiaSearch, check server stats, and log in with OAuth2 — with per-instance token persistence and pagination/search-scope quirks documented.

### [performance-optimization](performance-optimization/SKILL.md)

Measure and improve software performance through user-journey baselines, profiling, representative benchmarks, controlled experiments, and field verification. Includes guidance for missing telemetry, noisy measurements, proxy validation, regression ratchets, a reusable experiment record, and six output-quality evals. Routes stack-specific implementation to existing specialist skills.

### [platform-engineering](platform-engineering/SKILL.md)

Infrastructure as code, CI/CD, container orchestration, service networking — methodology and reference patterns for building and operating internal developer platforms.

### [playwright](playwright/SKILL.md)

Operate Playwright for browser automation: E2E test authoring with robust locators, network interception and mocking, parallel workers, CI integration, headless scraping, and accessibility snapshot checks. Ships a `pwrun` smoke harness (`--json`), a test-suite scaffold, 8 references, and 6 evals.

### [postgres](postgres/SKILL.md)

Operate PostgreSQL safely: configuration review, index and query-plan analysis, vacuum and bloat management, WAL archiving and point-in-time recovery, replication and failover, extensions, major-version upgrades, and evidence-based diagnostics. Ships the read-only `pgdiag` collector (`--json`, `--plan-for`, `--help` without a cluster), 9 dated references, tests, and 6 evals. Routes app data access to backend-engineering and schema design to data-architect/data-engineering.

### [privacy-engineering](privacy-engineering/SKILL.md)

Translate privacy principles and legal requirements into verifiable engineering artifacts — data-lifecycle records, privacy acceptance criteria, data-flow and access maps, retention/deletion verification plans, and privacy change reviews. Covers seven privacy dimensions (purpose, lifecycle/retention, access, deletion, tenant/isolation, residency, consent) as structured concerns, with specific guidance for agent traces and product analytics telemetry. Routes legal interpretation to legal-strategy and security implementation to secure-software-engineering. Ships 1 discovery brief, 5 templates, and 6 evals.

### [product-adoption](product-adoption/SKILL.md)

Diagnose and design product adoption — onboarding, activation, behavior change, feature discovery, rollout segmentation, and sustained use after launch. Covers consumer, B2B, internal-tool, and public-service contexts with evidence-based decision points (proceed, pause, stop, accelerate). Distinguishes acquisition, activation, adoption, retention, and expansion as separate stages with different owners and interventions. Ships 3 references (discovery brief, adoption lifecycle concepts, non-SaaS adoption contexts, behavior change and education) and 4 templates (adoption plan, activation/time-to-value diagnostic, segmentation and rollout record, sustained-use review).

### [product-analytics-and-measurement](product-analytics-and-measurement/SKILL.md)

Turn intended product outcomes into observable, governed evidence. Covers metric trees (leading/lagging indicators, countermetrics, guardrails), event and tracking plans (identity, session, data quality, ownership), instrumentation QA, funnels, cohorts, retention, adoption, dashboard contracts, privacy-aware measurement, and decision cadence. Routes statistical inference to data-scientist and data pipelines to data-engineering.

### [product-design-and-ux](product-design-and-ux/SKILL.md)

Turn validated evidence and approved product scope into traceable user-facing behavior: information architecture, plain-language content, task flows, applicable state and recovery models, interface contracts, authorized usability evidence, and observable engineering handoffs. Portable and framework-neutral; routes WCAG/ARIA depth to web-accessibility and formal software acceptance to spec-driven-development. Ships 10 focused references and 6 fillable templates.

### [product-discovery](product-discovery/SKILL.md)

Discover product requirements from human stakeholders — map who to talk to, ask questions that surface hidden assumptions, detect gaps in real time, resolve conflicts, and translate conversations into structured specs. Phase 0 upstream of any spec-driven pipeline. Ships 8 reference files covering stakeholder mapping, question patterns, gap detection, conflict resolution, transcript-to-spec distillation, AI-conducted discovery, power dynamics, and time-constrained discovery; plus 5 templates (discovery plan, interview guide, distillation worksheet, gap register, interpretation log).

### [product-experimentation](product-experimentation/SKILL.md)

Run end-to-end product experiments from assumption to decision — translate assumptions into testable hypotheses, select the right method (qualitative interviews, prototypes, concierge tests, fake doors, feature flags, A/B tests), define guardrails and ethics, and produce readouts that update the roadmap and decision record. Ships 4 references (discovery brief, method selection, guardrails and ethics, experiment readout) and 4 fillable templates (assumption map, experiment brief, guardrail and decision rule record, readout learning entry). Routes statistical design to data-scientist and rollout mechanics to release-engineering.

### [product-lifecycle](product-lifecycle/SKILL.md)

Route a product through its full lifecycle — discovery, strategy and portfolio choice, roadmap, UX and requirements, experimentation, delivery handoff, adoption, success, and lifecycle review — by composing existing specialist product skills with phase-entry evidence, handoff artifacts, and stop/escalation rules. A thin orchestration bundle that provides cross-skill routing and a lifecycle evidence ledger; never duplicates a specialist's methodology. Ships 2 references (phases with per-phase contracts and ledger spec, capability map), a discovery brief, an AGENTS.md loading guide, and 6 evals covering complete lifecycle trajectories, stopped/escalated paths, and evidence handoffs. Does not assume B2B SaaS; customer-success routing is conditional on product type.

### [product-lifecycle-learning](product-lifecycle-learning/SKILL.md)

Close the launch-to-learning loop for product features and capabilities — compare expected vs. observed outcomes using explicit epistemic categories (expected/observed/uncertain/inferred), update the assumption ledger, assess feature health across multiple dimensions, and make disciplined continue/improve/harvest/pivot/pause/retire decisions. Covers full retirement lifecycles with deprecation communication, migration paths, customer treatment during sunset, and internal cleanup. Produces durable retained learning records that feed back into roadmap, analytics, adoption, experimentation, and specifications. Ships 4 references (discovery brief, epistemic discipline, retirement lifecycle, feedback destinations) and 6 templates (outcome review, assumption ledger update, feature health record, retirement decision, sunset plan, retained learning record).

### [product-methodology](product-methodology/SKILL.md)

Product management frameworks for translating validated evidence into prioritized backlogs, documented decisions, specifications, and stakeholder communications. Covers RICE scoring, MoSCoW prioritization, opportunity solution trees, decision logs, spec drafting, and audience-specific stakeholder communication. Ships 7 reference files covering each framework and a source index, plus 2 fillable templates (decision log and spec). Picks up where product-discovery ends.


### [product-operations-and-governance](product-operations-and-governance/SKILL.md)

Define and run product governance — recurring decision rights, intake, portfolio cadences, evidence standards, and cross-functional operating contracts. Covers six review cadences (intake/opportunity, portfolio, roadmap, experiment, launch, lifecycle/health) with named accountable owners, minimum evidence standards per decision type, and escalation paths. Supports lightweight mode (small teams, minimal ceremony) and high-assurance mode (regulated/safety-critical) with configurable governance patterns. Distinguishes product governance from executive governance (routes to chief-of-staff-methodology, strategy-frameworks) and technical delivery gates (routes to release-engineering, spec-driven-development). Ships 1 reference (discovery brief), 5 fillable templates (operating model, decision-rights map, review cadence, exception record, escalation record), and 6 evals.

### [product-roadmapping-and-portfolio](product-roadmapping-and-portfolio/SKILL.md)

Build and maintain outcome-based product roadmaps and portfolio views that sequence strategic bets by evidence, not dates. Covers Now/Next/Later views, strategic-bet management with continue/pause/kill/revisit criteria, capacity allocation, dependency and confidence mapping, scenario planning, stakeholder narratives, and roadmap review cadences. Routes tactical prioritization (RICE, MoSCoW, Kano, OST) to their canonical owners. Ships 5 reference files, 3 fillable templates, a discovery brief, and 5 evals.

### [product-shaping](product-shaping/SKILL.md)

Set appetites instead of estimates and shape raw ideas into bounded pitches before committing time: Basecamp's Shape Up method adapted for teams whose builders include AI agents. Covers appetite-setting, problem narrowing (grab-bag detection), breadboard/fat-marker solution sketching including non-UI work, five-ingredient pitches, betting with circuit breakers, discovered scopes with hill-state tracking, scope hammering, and hybrid-adaptation practices — budget currencies, batched steering, verification cost inside scope, and kill criteria for non-converging agent loops. Ships 6 reference files (including an independent-evidence anti-patterns record), 2 fillable templates (pitch, scope map), and 6 evals. Upstream of product-methodology; consumes validated problems from product-discovery.

### [product-strategy](product-strategy/SKILL.md)

CPO methodology — product vision and strategy (North Star, product principles), competitive analysis and positioning, roadmap prioritization (RICE, Kano, OST), product-market fit frameworks (Sean Ellis test, retention curves), market sizing (TAM/SAM/SOM), platform strategy, product lifecycle management.

### [production-excellence](production-excellence/SKILL.md)
Cross-domain production gate model — assembles readiness, migration, recovery, capacity/cost, and incident-learning evidence into a launch or operational decision (go/no-go/defer/exception/escalation) with an accountable owner and a post-launch learning path. Composes 12 specialist skills (production-readiness, migration-engineering, resilience-and-recovery, capacity-and-cost-engineering, incident-learning, SRE, release, platform, security, data, QA, verification) without copying their runbooks. Ships 4 references (discovery brief, evidence packet, gate model, handoff record) and 5 integrated evals covering normal release, blocked launch, data migration, dependency outage, and cost/SLO conflict.

### [production-readiness](production-readiness/SKILL.md)

Assemble cross-domain production evidence into a risk-scaled launch decision. Defines three risk classes (Low/Standard/High) with proportional evidence requirements, an 11-category evidence checklist with named source or explicit gap for every category, and four launch-decision outcomes (Go/No-go/Defer/Exception) with accountable owners. Routes detailed technical checks to release-engineering, SRE, security, data, QA, platform, and implementation-planning. Ships 2 references (discovery brief, readiness record template) and 5 evals.

### [programming-principles](programming-principles/SKILL.md)

Distilled coding principles from 14 classic software engineering books (Clean Code, DDD, Refactoring, Release It!, DDIA, Code Complete, and more). Cross-cutting principles organized by concern, task-to-book mapping, per-book mini and full rule sets, and a structured code-assessment workflow.

### [promise-theory](promise-theory/SKILL.md)

Design and diagnose coordination in hybrid human + AI agent workforces using promise theory (Burgess/Bergstra): model agents as autonomous, coordination as voluntary offers plus acceptance, and trust as calibrated assessment. Covers delegation modeling, capability manifests and agent contracts, coordination-failure diagnosis, trust/verification calibration, and converting obligation-based designs to promise-based ones. Ships 7 references, 3 templates, a stdlib-only lint CLI, and 6 evals.

### [pydanticai](pydanticai/SKILL.md)

Build production-grade AI agents and graph-based state machines with PydanticAI and PydanticGraph. Covers agent creation, function tools with RunContext dependencies, structured output validation, streaming (text/events/graph nodes), a 20+ capability plugin system with on-demand loading (Thinking, WebSearch, MCP, Hooks, etc.), 16 model providers with FallbackModel and concurrency limiting, multi-agent delegation and programmatic hand-off, comprehensive testing with TestModel/FunctionModel, and the PydanticEvals evaluation framework. Includes the full PydanticGraph API — both BaseNode (class-based) and GraphBuilder (function-based) with parallel map/broadcast operations, joins with reducers, decisions, Mermaid rendering, and step-by-step execution. Ships 8 reference files covering core agents, capabilities/hooks, graph, models/output, patterns/integrations, testing/evals, worked examples, and an API surface quick reference.

### [qa-methodology](qa-methodology/SKILL.md)

QA and SDET methodology for senior-to-principal engineers — test strategy, automation, regression, risk-based prioritization, exploratory testing, mutation-guided test hardening, quality gates, AI code quality gates for agentic development, agentic eval design, career leveling, and SDET engineering. Ships 16 references, 6 templates, 3 assets, 2 tested scripts, and 10 evals.

### [rag-design](rag-design/SKILL.md)

Design personal and enterprise RAG across lexical, vector, graph, temporal, and multimodal evidence. Define a predictable retrieval harness, evidence-level authorization, agent memory maintenance, and acceptance tests.

### [raleigh](raleigh/SKILL.md)

Query, search, and download public datasets from the City of Raleigh Open Data portal. Wraps the ArcGIS REST API to access 170+ datasets — crime reports, food inspections, building permits, bike lanes, parks, zoning, traffic, budgets, and more. No API key needed. Ships a Python CLI with catalog, search, info, query, download, and categories commands.

### [react](react/SKILL.md)
React-specific component, hooks, state-flow, rendering, accessibility boundaries, testing, diagnostics, and Vite integration workflows.

### [release-engineering](release-engineering/SKILL.md)

Senior-to-principal release engineering methodology — release process models and CD pipelines, progressive delivery and feature flags, versioning and artifacts, readiness gates, rollback planning, change-governance and compliance evidence, DORA metrics, and multi-team release coordination. Ships 15 references, 6 templates, 4 assets, 5 stdlib-only Python CLIs, and 8 evals.

### [remote-systems-administration](remote-systems-administration/SKILL.md)

Administer and troubleshoot remote Linux, FreeBSD, NetBSD, OpenBSD, and macOS hosts safely, one system or a controlled fleet at a time. Covers SSH, Ansible, Paramiko, portable diagnostics, platform-specific services, packages, configuration, firewalls, rollback, and evidence-led verification.

### [repository-readiness](repository-readiness/SKILL.md)

Assess which engineering tasks a contributor or coding agent can perform across repositories, identify missing evidence and independently verify repairs. See the [75 checks and qualification results](docs/repository-readiness-qualification.md).

### [research-and-vault](research-and-vault/SKILL.md)

Run a repeatable research-to-notes sequence: gather sources, record URLs and dates, extract independent atomic claims, then create a durable note with explicit coverage gaps.

### [research-methodology](research-methodology/SKILL.md)

Turn an open question into a bounded, evidence-led investigation rather than a plausible-sounding synthesis.

### [resilience-and-recovery](resilience-and-recovery/SKILL.md)

Design, exercise, and evidence resilience and recovery behavior across systems and dependencies — graceful degradation, restore-based recovery, RTO/RPO decision records, game days, failover drills, data integrity verification, and recovery communication. Ships 7 references, 1 template, 1 discovery brief, and 5 evals.

### [restic](restic/SKILL.md)

Install, configure, operate, secure, automate, tune, troubleshoot, and recover restic backups across local, SFTP, S3-compatible, cloud, and REST backends. Ships deep references for repository selection, backup design, retention/prune, restore drills, threat modeling, performance, observability, migration, and recovery, plus safe preflight and verification scripts and scheduling templates.

### [secure-software-engineering](secure-software-engineering/SKILL.md)

Build security into software requirements, design, implementation, review, and release decisions. Covers threat modeling, authorization, data and secret handling, dependencies, tenant isolation, security evidence, incident learning, and AI boundaries without treating a checklist as proof of security.

### [security-audit-methodology](security-audit-methodology/SKILL.md)

Give authorized teams a disciplined way to identify and prioritize security risks without mistaking a checklist for a security guarantee.

### [semantic-spacetime](semantic-spacetime/SKILL.md)

Model and diagnose shared semantic ground between agents with Mark Burgess's Semantic Spacetime: discrete graph spacetimes where meaning evolves over time, typed gamma(3,4) edges expose semantic drift and absorbing states, and cooperative promises carry causality.

### [seo](seo/SKILL.md)

Audit and improve visibility across traditional search, answer engines, and generative search, with provider-scoped evidence and reproducible measurement.

### [site-reliability-engineering](site-reliability-engineering/SKILL.md)

Build practical reliability practices around the work teams actually perform: measurable service objectives, useful alerts, incident response, and learning-oriented follow-up.

### [slack](slack/SKILL.md)

Operate Slack workspaces from the terminal: list channels, read messages, follow threads, search history, list files, and verify webhook signatures. Ships a bounded stdlib CLI with `--json`, `--limit`, and a `--dry-run`/`--yes` mutation gate for sends.

### [software-architecture](software-architecture/SKILL.md)

Design and review software architectures from business drivers through system boundaries, tradeoffs, runtime behavior, evolution, and architecture practice. Use for greenfield or target architecture, modular-monolith decisions, distributed consistency and failure behavior, fitness evidence, and architecture reviews; route reverse engineering, interfaces, data, implementation, platform, security, and migration execution to their specialist owners.

### [software-architecture-analysis](software-architecture-analysis/SKILL.md)

Reverse-engineer a software codebase to understand its architecture, data flow, privacy posture, feature surface, coupling, quality characteristics, data ownership, and workflow recovery — then produce an evidence-grounded clean-room design document, PRD, or migration plan under new constraints. Includes interface extraction, decomposition-readiness, and architecture health assessment guidance.

### [solarpunk](solarpunk/SKILL.md)

Explore and practice solarpunk across visual art, fiction, everyday living, adaptive reuse, ecological design, community infrastructure, and hopeful collective futures. Includes globally adaptable guidance, annotated research, public examples, and creative and practical templates.

### [solo-startup](solo-startup/SKILL.md)

Choose, validate, and operate a solo business within one founder's cash, time,
distribution and support capacity. Connect customer evidence to a bounded offer,
capacity-aware economics and a proceed/revise/stop decision, with primary-source
research and routes to existing discovery, financial and operating skills.

### [spec-driven-development](spec-driven-development/SKILL.md)

Design and run a Spec-Driven Development (SDD) pipeline for AI software factories — where structured specifications are the input, AI agents generate the code, and quality gates enforce correctness at each pipeline phase. Covers the 5-phase pipeline (SPECIFY → DECOMPOSE → IMPLEMENT → VERIFY → DELIVER), 4 phase gates with APPROVED/CONDITIONS/REJECTED verdicts, 7 spec quality gates, a methodology selection matrix (BDD, OpenAPI, AsyncAPI, DbC, TLA+, ADRs, C4), NFR encoding patterns, format translation (PRD → SPEC.md → Gherkin → OpenAPI), gate recovery and revision workflows, and a worked example SPEC.md. Ships 4 templates, 9 reference files, and 2 validation scripts. Tool-agnostic — works with Claude Code, Cursor, Hermes Agent, Devin, OpenHands, and droid. Not for single small changes, the intent-to-delivery control-plane protocol (see bmad), or unvalidated problems (product-discovery).

### [spring-ai](spring-ai/SKILL.md)

Build and diagnose Spring AI integrations with version-aware setup, ChatClient/advisors, retrieval, scoped memory, tool/MCP boundaries and observability. Includes a read-only Maven/Gradle diagnostic CLI with explicit static-analysis limits.

### [strategy-frameworks](strategy-frameworks/SKILL.md)

Structure organizational strategy decisions about direction, industry structure, growth, capital allocation, acquisitions, and portfolios. Uses frameworks as prompts for evidence and trade-offs, not automatic recommendations.

### [stripe](stripe/SKILL.md)

Read Stripe account state from the terminal — balance, payment intents, and subscriptions — with guarded subscription cancellations. Ships a read-only-first stdlib CLI with `--json`, `--limit`, and a `--dry-run`/`--yes` mutation gate for cancellations (period-end default).

### [supabase](supabase/SKILL.md)

Develop, self-host, and administer Supabase across the CLI local stack, managed projects, and the official Docker deployment. Covers reproducible migrations, RLS and pgTAP testing, generated client types, Auth, REST, Realtime, Storage, Edge Functions, TLS, secrets, backups, restores, release-set upgrades, and evidence-led troubleshooting.

### [system-one](system-one/SKILL.md)

Design, integrate, evaluate, self-host, and troubleshoot System One decision models such as TypeSafe Jev and Convai Innovations Laya: typed probabilistic judgments inside deterministic software, local/VPC inference, calibration, operations, and failure diagnosis.

### [systematic-debugging](systematic-debugging/SKILL.md)

4-phase root cause debugging protocol: understand bugs before fixing. Covers schema/environment divergence, exception type specificity in fallback chains, progressive characterization grids for API/retrieval failures, dependency source detection (editable dev forks), macOS sandboxed application debugging, and the Rule of Three for recognizing architectural problems. Adapted from [obra/superpowers](https://github.com/obra/superpowers) (MIT) with significant expansion from real-world use.

### [tabpfn](tabpfn/SKILL.md)

Operate versioned tabular foundation-model checkpoints, labeled context, calibration and adaptation with a tested offline leakage/capacity screen and explicit weight-license boundaries.

### [tailscale](tailscale/SKILL.md)

Self-hosted Tailscale/Headscale VPN ecosystem. Seven sub-skills covering Headscale server deployment, ACL/tailnet policy authoring, Tailscale client configuration, node lifecycle (auth keys, registration, tagging, decommissioning), subnet routing and exit nodes, DERP relay infrastructure, and backup/migration. Ships 23 scripts with `--json` and `--dry-run` support, 8 reference documents, and 6 templates.

### [teach-me](teach-me/SKILL.md)

Learn through researched explanations, brief diagnostic tasks, adaptive practice, and corrective feedback. Separates assisted success from independent application, transfer, and delayed retention, and invites a break when the agreed goal is demonstrated.

### [technical-documentation](technical-documentation/SKILL.md)

Make documentation useful at the moment someone needs to install, operate, extend, or troubleshoot a system.

### [technical-program-management](technical-program-management/SKILL.md)

Manage technical programs made of multiple related projects, products, teams, or vendors: establish the program mandate and benefits, align component work, manage cross-project dependencies and shared capacity, govern risks and decisions, coordinate transformation and adoption, and communicate program health to executives, delivery teams, and partners. Complements technical-project-management rather than replacing single-project control.

### [technical-project-management](technical-project-management/SKILL.md)

Manage technical projects from initiation through closure: choose and tailor delivery approaches, coordinate teams and vendors, maintain credible forecasts, handle scope changes, recover troubled projects, and hand off operations. Adapts to teams without a PM and experienced TPMs. Ships a research source ledger, four real-world cases, focused references, seven templates, a tested read-only schedule calculator, and output-quality evals. Routes detailed planning, Kanban, product choices, and release mechanics to their specialists.

### [technology-radar](technology-radar/SKILL.md)

Turn technology preferences and architecture-governance choices into explicit, reviewable decisions with owners, evidence, and a proportionate adoption posture.

### [telemetry](telemetry/SKILL.md)

Operate the Prometheus + OpenTelemetry + Loki observability stack as one unit: scrape config, recording and alerting rules, relabeling, retention, and HA; OpenTelemetry Collector pipelines (receivers, processors, exporters, sampling, trace/span correlation); and Loki ingest, LogQL, retention, and label design. Ships the read-only `telemetry-check` script (rule sanity + scrape-target reachability, `--json`), fixtures, tests, dated references, and 6 evals. Routes strategy to platform-engineering and dashboards to grafana.

### [tempest](tempest/SKILL.md)

Hyper-local weather from a WeatherFlow Tempest station over the REST API and the hub's local UDP broadcast: current conditions, forecast, historical observations, and real-time decoded datagrams (obs_st, rapid_wind, evt_precip, evt_strike, hub_status) with metric-native values and conversion guidance. Not for generic city forecasts without a station, or weather hardware from other vendors.

### [terraform](terraform/SKILL.md)

Operate Terraform and OpenTofu safely across the whole infrastructure lifecycle: module structure, state backends and locking, plan/apply workflow, drift detection, remote state, upgrade and refactor flows, and evidence-based diagnostics. Ships the agent-first `tfops` wrapper with direct state-file analysis, a `--dry-run`/`--yes`/`--force` mutation gate, tests, and dated references.

### [three](three/SKILL.md)

Build browser-based Three.js and WebGL scenes, animations, and interactive 3D visualizations.

### [tmdb](tmdb/SKILL.md)

The Movie Database API from the terminal. Search and discover movies and TV by genre, certification, rating, and date range. Check trending, upcoming, and now playing. Free API key from themoviedb.org.

### [traefik](traefik/SKILL.md)

Deploy, configure, secure, and maintain Traefik v3 reverse proxy — Docker provider, HTTP/TCP/UDP routing, TLS/ACME (Let's Encrypt), middlewares, observability, API, and production deployment. Covers the full static config schema, all 25+ built-in middlewares with YAML config, ACME certificate resolvers with DNS-01/HTTP-01/TLS-ALPN-01 challenges, Docker label reference for routers/services/middlewares, TCP/UDP routing with SNI matching, Prometheus/OpenTelemetry metrics and access logs, and production-ready Docker Compose deployments with security hardening. Ships 10 reference files covering every major feature area.

### [training-data-annotation](training-data-annotation/SKILL.md)

Design reliable training-data annotation and active-learning workflows: label definitions, acquisition policies, representative audits, annotator conditions, adjudication, provenance and cost-quality stopping.

### [trakt](trakt/SKILL.md)

Trakt.tv media discovery from the terminal. Browse trending, anticipated, and popular movies and TV shows. Read-only — uses only a Client ID, no OAuth required.

### [transistor](transistor/SKILL.md)

Operate Transistor.fm podcast hosting from the terminal: verify API access, browse shows and episodes with JSON:API-aware output, run the episode publish lifecycle (create draft, attach audio, publish or schedule via the dedicated publish endpoint), pull download analytics, and manage private podcast subscribers and webhooks.

### [travel-guide](travel-guide/SKILL.md)

Create personalized, source-grounded travel dossiers from a destination, dates, duration, travelers, and constraints. Ask only the questions that change the plan, research current logistics, and produce a cited PDF or responsive companion web page with private/shareable output options.

### [unsloth](unsloth/SKILL.md)

Install and operate Unsloth Core, Studio, and Desktop for local inference, LoRA/QLoRA training, advanced objectives, checkpoint recovery, and verified model export. Includes offline environment and dataset checks, official-source research, and reproducible experiment guidance.

### [vercel-eve](vercel-eve/SKILL.md)

Build, deploy, self-host, secure, and troubleshoot durable backend AI agents with Vercel Eve. Covers the filesystem-first agent project, typed tools, skills, subagents, connections, sandboxes, durable sessions, Vercel deployment, and the operational contracts required for a Node-hosted deployment.

### [verification-methodology](verification-methodology/SKILL.md)

Replace completion claims with a disciplined evidence trail that shows what was checked, what passed, and what remains uncertain.

### [verified-delivery](verified-delivery/SKILL.md)

Deliver an authorized change end to end — implement, verify, merge, and confirm the merged state — without losing the thread when a hard limit interrupts the work.

### [vite](vite/SKILL.md)

Vite-specific configuration, plugins, modes, environment boundaries, dependency optimization, development server diagnostics, builds, previews, and deployment verification.

### [vllm](vllm/SKILL.md)

Operate, configure, benchmark, and troubleshoot vLLM inference servers: Docker and Kubernetes deployment, quantization-aware model configuration (tensor parallelism, KV cache), the OpenAI-compatible API surface, throughput/latency benchmarking, continuous batching tuning, GPU operation, and upgrade/rollback. Ships a read-only `vllm-health` probe (`--json`), serving-config and benchmark-run-record templates, 7 dated references, tests, and 6 evals. Routes serving methodology to ml-engineering and the llama.cpp stack to llama-cpp.

### [waiting-list](waiting-list/SKILL.md)

Design and build honest, resilient waitlist portals for anticipated goods and services, including interest lists, referral queues, virtual waiting rooms, appointment backfills, contact verification, runtime CRM delivery, and scarce-inventory allocation.

### [web-accessibility](web-accessibility/SKILL.md)

Design, build, and review accessible web interfaces through native semantics, keyboard and focus contracts, error recovery, adaptive UI, assistive-technology testing, and WCAG 2.2-informed evidence without mistaking automated scans for conformance.

### [wonderer-methodology](wonderer-methodology/SKILL.md)

Explore adjacent ideas and overlooked angles without prematurely choosing an answer. Produces bounded maps of distinct leads tethered to a seed, with explicit speculative status, search limits, and a handoff to deeper research. Adapted from hermes-profiles.

### [woodpecker-ci](woodpecker-ci/SKILL.md)
Operate self-hosted Woodpecker CI from installation through production troubleshooting. Covers Forgejo/Gitea integration, server and agent setup, Docker and Kubernetes backends, workflow syntax, secrets, plugins, matrices, CLI/local execution, upgrades, security, and incident response.

### [workflow-architect](workflow-architect/SKILL.md)

Discover your actual workflow through conversation or passive observation, then generate a tailored skills bundle that encodes it as loadable agent skills with trigger conditions. Dual mode: active interrogation (guided 8-15 question interview) or passive observation (analyzes session context from what you actually did). Output includes sub-skills per workflow phase, a manifest with trigger conditions, a Mermaid decision map, and optionally a kanban board if the workflow is linear. Keeps its guided interview inside the parent as a reference, with two sub-skills for observation and bundle generation, supporting references, templates, and worked examples.

### [writers-helper](writers-helper/SKILL.md)

A complete writing companion for fiction and nonfiction: premise and planning, outlining and worldbuilding, research, drafting and finishing, editing and revision, creative blocks and prompts, writing habits, and the business of publishing — book proposals, query letters, synopses, agents, publishers, and book deals. Ships 10 expert references, 13 fill-in templates, and 5 Python tools (prompt generator, session planner, manuscript stats analyzer, habit journal, submission tracker). Distilled from a 44-book writing-craft and publishing library.

### [yc-default-alive-calculator](yc-default-alive-calculator/SKILL.md)

Paul Graham's "Default Alive / Default Dead" framework as a deterministic CLI tool. Given revenue, burn rate, cash on hand, and growth rate, compute whether a startup will reach profitability before running out of money. Ships a month-by-month projection engine, burn multiple analysis, lever identification, and actionable verdict (ALIVE / DEAD / MARGINAL). Python 3.9+ with zero external dependencies.

### [yc-weekly-growth-compass](yc-weekly-growth-compass/SKILL.md)

Paul Graham's "Startup = Growth" framework as an operational weekly practice. Computes growth rates from single-period or time-series data, benchmarks against YC tiers (1% concerning → 10%+ outstanding), projects compound growth, and frames every decision through the compass question: "Does this serve your target growth rate?" Python 3.9+ with zero external dependencies.

### [youtube-thumbnail](youtube-thumbnail/SKILL.md)

Design truthful, compelling YouTube thumbnails with video-grounded concepts, title pairing, small-screen visual checks, current platform requirements, reusable briefs, and evidence-aware testing guidance.

---

## Installation

Choose an installation method by how your harness discovers skills. Shared `SKILL.md` syntax does not imply shared search paths, tools, or update behavior.

| Installation method | Use it for | Maintenance |
|---------------------|------------|-------------|
| [`skills` CLI](#skills-cli-cross-harness) | Supported harnesses, including OpenClaw | Update installed skills, or rerun `add` to include new catalog entries |
| [Local checkout or skill directory](docs/harness-installation.md#local-checkout-or-skill-directory) | Harnesses that scan configured directories | Refresh the checkout, synchronize copies if used, then verify discovery |
| [Harness-managed installation](docs/harness-installation.md#harness-managed-installation) | Native plugins, Moltis imports, ZeroClaw bundles | Use that harness's refresh and activation procedure |

See the [harness installation and maintenance guide](docs/harness-installation.md) for OpenClaw, Moltis, PicoClaw, NullClaw, ZeroClaw, NanoClaw, Grok Bot, and Meta Muse, including known compatibility limits.

### `skills` CLI (cross-harness)

Install the **full catalog** for your harness with the open [`skills` CLI](https://github.com/vercel-labs/skills) (requires Node.js 22.20+ with npm, and Git). Choose your harness's command below; these install globally for use across projects.

| Harness | Install the full catalog |
|---------|-------------------------|
| OpenAI Codex | `npx skills add magnus919/agent-skills --skill '*' --agent codex --global --yes` |
| Claude Code | `npx skills add magnus919/agent-skills --skill '*' --agent claude-code --global --yes` |
| OpenCode | `npx skills add magnus919/agent-skills --skill '*' --agent opencode --global --yes` |
| GitHub Copilot | `npx skills add magnus919/agent-skills --skill '*' --agent github-copilot --global --yes` |
| Cursor | `npx skills add magnus919/agent-skills --skill '*' --agent cursor --global --yes` |
| Gemini CLI | `npx skills add magnus919/agent-skills --skill '*' --agent gemini-cli --global --yes` |
| OpenClaw | `npx skills add magnus919/agent-skills --skill '*' --agent openclaw --global --yes` |
| Hermes Agent | `npx skills add magnus919/agent-skills --skill '*' --agent hermes-agent --global --yes` |

Keep the quotes around `'*'` so your shell passes the wildcard to the CLI. For a project-only install, omit `--global` and run from the project directory. In Hermes releases with project-local skill support, [trust the project](#hermes-agent) to enable its installed skills.

To inspect the catalog or install a smaller selection instead:

```bash
npx skills add magnus919/agent-skills --list
npx skills add magnus919/agent-skills --skill systematic-debugging --agent codex --global --yes
```

`--skill` matches the name in `SKILL.md`. Top-level bundle umbrellas such as `neckbeard` are included.

#### Install a workflow

Run one of these examples from a Git project to install the starting skill just for that project. The examples use Hermes Agent. For another harness, use its `--agent` value from the table above and follow its activation steps.

**Review a pull request.** Start with [code-review](code-review/SKILL.md). Add [web-accessibility](web-accessibility/SKILL.md) when the change needs a browser accessibility review.

```bash
npx skills add magnus919/agent-skills --skill code-review --agent hermes-agent --yes
# Optional
npx skills add magnus919/agent-skills --skill web-accessibility --agent hermes-agent --yes
```

**Decide whether an agent may act.** Start with [ai-governance](ai-governance/SKILL.md). Add [agent-production-operations](agent-production-operations/SKILL.md) when you also need to put the decision into effect at runtime.

```bash
npx skills add magnus919/agent-skills --skill ai-governance --agent hermes-agent --yes
# Optional
npx skills add magnus919/agent-skills --skill agent-production-operations --agent hermes-agent --yes
```

In Hermes, review the installed skill files, run `hermes skills trust` from that project, and check `hermes skills list --enabled-only`. To find more starting points, use the [catalog](#skills) or list installable names with `npx skills add magnus919/agent-skills --list`.

### Updating and refreshing

If you installed a selection through the CLI, use `skills update` to refresh installed skills while keeping the selection. The command also checks installed skills from other repositories in that scope.

```bash
# Update globally installed skills
npx skills update --global

# Update project skills; run from that project's directory
npx skills update --project
```

To add a newly published skill to a selection, use `skills add` with its name. Rerun your harness's full-catalog `add` command only if you want the whole catalog, including newly added skills. Keep the same harness and global or project scope as your original install. Start a fresh agent session unless your harness documents automatic refresh, and verify discovery. Refreshes can replace installed files, so keep personal edits in a separate skill or fork. See the [CLI update reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-update).

Updates do not necessarily remove skills deleted or renamed upstream. Review obsolete entries separately, and use your installer's removal command for copies you no longer want.

For native plugin installs or a mounted checkout, use the matching refresh instructions below or in the [maintenance guide](docs/harness-installation.md). Choose one installation method per harness to avoid duplicate skills.

The [skills.sh catalog page](https://skills.sh/magnus919/agent-skills) is populated from installation telemetry rather than a separately submitted registry manifest.

### Repository validation

Contributors need Python 3.10+ and Ruby 2.6+ for local development. CI currently runs the validation workflow with Python 3.12 and Ruby 3.3; the checked-in `.venv` uses the pinned development dependencies in `requirements-dev.txt`. Run the focused checks first, then the complete repository gate:

```bash
python3 scripts/check-catalog-set.py
python3 scripts/check-artifacts.py
python3 scripts/validate-evals.py
make validate
```

`check-catalog-set.py` emits JSON by default and also accepts the explicit `--json` selector. It compares canonical top-level `SKILL.md` names with the Claude, Codex, Agents, and `llms.txt` projections, rejecting missing, extra, duplicate, retired, nested, or infrastructure entries. Regenerate projections from source metadata when needed:

```bash
ruby scripts/gen-claude-marketplace.rb --write
ruby scripts/gen-codex-plugin.rb --write
ruby scripts/gen-llms-txt.rb --write
```

The eval manifest contract is checked with `python3 scripts/validate-evals.py`; use `python3 scripts/eval-coverage.py` for the current coverage report and `python3 scripts/test-eval-validation.py` for focused validator tests. Lifecycle matrix and fake-adapter coverage are verified with `ruby scripts/validate-lifecycle-matrix.rb` and `CORPUS_OUT_DIR=/tmp/lifecycle-evals-runs-local bash lifecycle-evals/scripts/run-corpus.sh`.

### Harness-native installation

Each harness controls skill discovery, activation, and execution. Follow its setup guide for directory paths, scope, and enablement; installing the files alone may not activate them.

| Harness | Setup Guide |
|---------|-------------|
| **Claude Code** | See below |
| **OpenCode** | [opencode.ai/docs/skills](https://opencode.ai/docs/skills) |
| **OpenAI Codex** | See below |
| **GitHub Copilot** | [docs.github.com/en/copilot/concepts/agents/about-agent-skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| **Cursor** | [cursor.com/docs/context/skills](https://cursor.com/docs/context/skills) |
| **Gemini CLI** | [geminicli.com/docs/cli/skills](https://geminicli.com/docs/cli/skills) |
| **Hermes Agent** | See below |
| **OpenClaw and other personal-agent harnesses** | [Installation and maintenance guide](docs/harness-installation.md) |

### Claude Code

**Install the full catalog:**

```bash
npx skills add magnus919/agent-skills --skill '*' --agent claude-code --global --yes
```

Rerun that command periodically to refresh the catalog, including new skills.

**Optional individual plugins:** this repository also ships a Claude Code plugin marketplace. Add it once, then install selected skills as plugins:

```
/plugin marketplace add magnus919/agent-skills
/plugin install cli-builder@magnus-agent-skills
```

Every top-level skill and bundle is listed in `.claude-plugin/marketplace.json`. Installed skills are namespaced by plugin name (for example, `/cli-builder:cli-builder`). To refresh the marketplace listing, run `/plugin marketplace update magnus-agent-skills` inside Claude Code. To update an installed plugin, run this in your shell:

```bash
claude plugin update cli-builder@magnus-agent-skills
```

Repeat for each installed plugin, or enable auto-update for this marketplace in `/plugin` → Marketplaces. Marketplace updates do not install newly added plugins; use the full-catalog CLI route above to keep the whole set installed. See [Claude Code plugin updates](https://code.claude.com/docs/en/discover-plugins#update-one-plugin-now).

### Hermes Agent

Choose [project-local](docs/harness-installation.md#hermes-agent-discovery-and-refresh), a global CLI or tap install, or a configured checkout. For project-local skills, Hermes looks in `.hermes/skills/` and `.agents/skills/` at the Git root. Review the project skills and run `hermes skills trust` there to enable discovery. Start a new session from that project and verify the effective skill with `hermes skills list --enabled-only`. Use the documented global CLI command for releases without project-local discovery.

**Mount the entire repository** — clone it first:

```bash
git clone https://github.com/magnus919/agent-skills.git "$HOME/agent-skills"
```

Then point Hermes at the checkout in `~/.hermes/config.yaml`:

```yaml
skills:
  external_dirs:
    - ~/agent-skills
```

Paths support `~` and `${VAR}` expansion. After pulling, start a new session and verify the skills Hermes discovers:

```bash
git -C "$HOME/agent-skills" pull --ff-only
```

If you used the `skills` CLI instead, follow the [refresh instructions for your original scope](#updating-and-refreshing).

Same-name skills resolve in order from project to local profile to `skills.create_dir` to external directories. A writable external checkout can be edited by Hermes skill-management actions. Mount it read-only or restrict the Hermes process's filesystem access if you want updates to come only from Git. See [Hermes discovery and refresh](docs/harness-installation.md#hermes-agent-discovery-and-refresh) for the installation and update details.

**Install individual skills** — add the repository as a tap, then cherry-pick:

```bash
hermes skills tap add magnus919/agent-skills
hermes skills search <query>
hermes skills install <skill-name>
```

Tap skills install into `~/.hermes/skills/` like any other hub skill. Use `hermes skills check` to see when updates are available and `hermes skills update` to refresh installed hub skills. This does not subscribe you to new catalog entries; use the mounted checkout or full-catalog CLI command for those. See the [Hermes skills CLI reference](https://hermes-agent.nousresearch.com/docs/reference/cli-commands/).

### OpenAI Codex

**Install the full catalog:**

```bash
npx skills add magnus919/agent-skills --skill '*' --agent codex --global --yes
```

Rerun that command periodically to refresh existing skills and include new ones.

**Native plugin alternative:** this repository also bundles all public skills in one Codex plugin. With a Codex CLI that supports `plugin add`:

```bash
codex plugin marketplace add magnus919/agent-skills
codex plugin add magnus919@magnus919
```

All public skills are bundled in a single plugin. Codex discovers them from the `skills` array in `.codex-plugin/plugin.json`. Refresh the marketplace snapshot with:

```bash
codex plugin marketplace upgrade magnus919
```

Use Codex's plugin management UI to apply available plugin updates, then start a new session. Plugin commands vary by Codex version; check `codex plugin --help` if yours differs, or use the cross-harness CLI route above.

**Local/repo-scoped install** (for contributors or single-skill use):

```bash
mkdir -p .agents/skills
ln -s ../../systematic-debugging .agents/skills/systematic-debugging
```

Codex scans `.agents/skills/` in every directory from cwd up to the repo root.

### Generic / Other Frameworks

The [agentskills.io clients page](https://agentskills.io/clients) maintains an up-to-date list of every agent framework that supports the Agent Skills format, with links to each one's setup instructions. Format support is a starting point: follow the framework's documentation for discovery and activation, and check each skill's tool, dependency, and environment requirements. See our [harness matrix](docs/harness-installation.md#harness-compatibility) for documented routes and unverified integrations.

For another harness supported by the `skills` CLI, use its [agent identifier](https://github.com/vercel-labs/skills#supported-agents) in the full-catalog command above and rerun it periodically.

For frameworks without built-in skill loading, clone the full repository with `git clone https://github.com/magnus919/agent-skills.git` and refresh it with `git -C agent-skills pull --ff-only`. The format is intentionally simple:

1. Place the skill directory in your agent's accessible file path
2. The agent reads `SKILL.md` when triggered by keywords in the task
3. Supporting files in `references/`, `templates/`, and `scripts/` are loaded on demand

You can also instruct your agent to read specific `SKILL.md` files at session start, or reference skills in your agent's system prompt or CLAUDE.md/AGENTS.md.

---

## Contributing

Skills follow the [Agent Skills specification](https://agentskills.io/specification.md). See [CONTRIBUTING.md](CONTRIBUTING.md) for the contributor workflow, [the Code of Conduct](CODE_OF_CONDUCT.md) for community expectations, and `AGENTS.md` for agent-specific loading and compliance guidance.

Before submitting a new skill:
1. Ensure `SKILL.md` has valid YAML frontmatter (required: `name`, `description`)
2. The `name` field must match the parent directory name
3. Keep `SKILL.md` under 500 lines and 5,000 tokens
4. Move detailed reference material to `references/` for progressive disclosure
5. Run the canonical-skill validator: `ruby scripts/validate-skills.rb` (vendored `agent-council/profiles/skills/` content is intentionally excluded)
6. Validate with `skills-ref validate ./my-skill` if available

---

## License

MIT — see [LICENSE.md](LICENSE.md) for full terms.
