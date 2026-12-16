---
name: ontology-engineering
description: >-
  Design, align, test and evolve ontologies, concept schemes and semantic mappings.
  Use for competency questions, disputed definitions, identity and role modeling,
  taxonomy or thesaurus design, ontology reuse, SKOS alignment, OWL inference,
  SHACL constraints, semantic interoperability and historical meaning changes.
  Do not use for graph storage operations, general platform selection, retrieval
  tuning or Semantic Spacetime analysis alone. Route those to data-engineering,
  data-architect, rag-design or semantic-spacetime.
license: MIT
---

# Ontology engineering

Start with the decision that two people or systems might make differently. Find a realistic example on which their interpretations disagree. Show what would settle it. Answer a bounded question directly. Run the full lifecycle only for a project that needs it.

For a temporary decision model, record reuse, promotion and retirement conditions. See [decision ontology](templates/decision-ontology.md).

When an AI mapping silently substitutes roles, compare source, storage, decision and model assumptions. See [four schema assessment](references/four-schema-assessment.md).

## When not to use

- For architecture or product ownership use `data-architect`. For ingestion, storage, joins or publishing pipelines use `data-engineering`. Bring disputed identity, meaning and semantic acceptance back here.
- For ranking or graph retrieval use `rag-design`. For runtime resolution or tool presentation use `harness-engineering`. For specialized graph distance, trajectories and drift use `semantic-spacetime`.
- A glossary, code list, approved lookup or query may suffice. Demonstrate it on the decisive cases before adding machinery.

## Choose an entry point

1. **Assess.** State consumer, decision, harm, scope, evidence and simplest alternative. For representation choice read [scope and representation](references/scope-and-representation.md). Return the least complex adequate artifact and its limits.
2. **Plan.** For a program or workshop use [methods and leadership](references/methods-and-leadership.md), [charter](templates/charter.md) and [workshop](templates/workshop.md). Choose a lifecycle, assign a domain adjudicator and identify dissent. Keep estimated costs and assumptions explicit.
3. **Repair.** For an inherited failure freeze the exact model, imports, data, mappings, queries, inference settings, permissions and result. Reproduce before editing. Vary one factor at a time. Use [time and evidence](references/evidence-and-time.md) for late corrections and [change record](templates/change.md) for the hypothesis and disconfirming test.
4. **Build or review.** Start at the earliest uncertain step below. Use the [worked cases](references/worked-cases.md) when the reader needs a concrete example.

## Build one testable slice

### 1. Elicit the question

Ask the user to decide a normal case, its nearest exclusion, an ambiguous record and a missing-evidence case. Reuse supplied evidence first. Preserve legitimate differences by purpose, jurisdiction and time. Record who may decide each issue. Protect private records and independent test answers.

Use [elicitation](references/elicitation-and-questions.md) for question purpose and [question card](templates/question.yaml) with its [example](fixtures/question.yaml). Scope questions specify capability. Design questions need witnesses and judgment. Validation questions need a pinned expectation. Keep a sealed set of unseen cases outside authoring inputs.

### 2. Select commitments and reuse

- For terminology, instances, identifiers, parts or roles consult [identity and taxonomy](references/identity-and-taxonomy.md). Ask what can change while the thing remains the same. Separate records from their referents.
- For candidate standards check [reuse and standards](references/reuse-and-standards.md). Compare a reference, import, module, pattern and local alternative against mandatory questions. Confirm rights, version and dependency consequences before recommending distribution.
- For federation, crosswalks and mergers use [alignment and modules](references/alignment-and-modules.md), [crosswalk](templates/alignment.tsv) and [module register](templates/module.md). Test inclusion in each direction with distinguishing examples. A shared label cannot establish identity.

### 3. State the model and its consequences

Read each edge aloud in both directions. Record scope and quantifiers in [term and axiom cards](templates/term-and-axiom.md). Use [patterns](references/modeling-patterns.md) when a role, time, measurement, event or evidence source qualifies a relation. Keep conceptual meaning, formal commitments and implementation distinct.

For formal review read [logic and constraints](references/logic-and-constraints.md). Predict intended and forbidden inferences, decide what must be recorded and state the reasoning regime. An absent triple alone establishes neither falsity nor inconsistency. Check consistency before classification, then satisfiability and target coverage separately.

### 4. Bind to sources

For inferred joins use [automated discovery](references/automated-discovery.md) and the [relationship record](templates/relationship.md).

Use [mappings and access](references/mappings-and-access.md), [mapping contract](templates/mapping.yaml) and [example](fixtures/mapping.yaml). Verify source authority, actual grain, identifier scope, sentinel values, multiplicity and time boundaries. Reconcile component counts before and after transformations. A resolvable obsolete view can still answer the wrong question.

For agent proposals or feedback use [assisted construction](references/assisted-construction.md) and [proposal log](templates/proposal.md). Track evidence origins. Distinguish generated suggestions, observed outcomes and confirmed authority. Never upgrade confidence solely because multiple agents copied one source.

### 5. Verify, validate and decide

Use [evaluation and helper contracts](references/evaluation.md) with the [evidence worksheet](templates/evidence.md). Verify parsability, logic, shapes, references, provenance and physical bindings separately. Compare against independent domain answers and an equally curated simpler alternative. Check held-out tasks and unrelated consumers. Test one deliberate error that still executes.

For study claims, contested authority or changing standards check the [source register](references/sources.md). Mark missing evidence and untested behavior. Name the smallest check that could reverse the recommendation.

### 6. Govern change

For publication, dependency changes, deprecation and retirement use [stewardship](references/stewardship.md), the [release record](templates/release.md) and [retirement record](templates/retirement.md). Identify affected consumers and how to restore the last compatible tuple. Preserve retired identifiers and historical decisions. This skill prepares artifacts and recommendations. Its helpers only read local inputs.

## Local checks

Run from the skill root with Python 3.10+. See the evaluation reference for the version 1 contracts and limits. All examples use synthetic data. Use the bundled trusted fixtures only for the optional RDF example.

~~~sh
python3 scripts/check_trace.py --suite templates/question-suite.json
python3 scripts/profile_mapping.py --left fixtures/assignments.csv --right fixtures/providers.csv --contract templates/mapping.json
python3 scripts/compare_answers.py --baseline fixtures/baseline.json --candidate fixtures/candidate.json --oracle templates/evidence.json
python3 scripts/impact.py --dependencies fixtures/dependencies.json --changed M-H1
# Optional with rdflib==7.6.0
python3 scripts/run_example.py --case handover
~~~

Replace the right CSV with `fixtures/duplicate.csv` for a failing control. The dispatch example uses [assignments](fixtures/assignments.ttl), [overlap](fixtures/overlap.ttl), [coverage query](fixtures/handover.rq) and [triage query](fixtures/missing.rq). For semantic qualification use [shape](fixtures/shape.ttl), [empty class](fixtures/empty-class.ttl) and [instance](fixtures/instance.ttl) with the tests described in the evaluation reference.

## Hand off only the unresolved work

- Send disputed organizational boundaries to `enterprise-architecture`, approval rights to `ai-governance` and inference exposure to `privacy-engineering`.
- Send a question roster, independent answers and error categories to `agent-evals-and-observability` for behavioral comparisons. Route cross-system testing to `qa-methodology`.
- Send source lineage and invalidations to `multi-agent-coordination`, versioned bundle contents to `open-knowledge-format` or synchronization contracts to `digital-twin`.
- Send decisions and consequences to `adr-authoring`, compatibility changes to `api-design-and-evolution` and the version tuple and rollback criteria to `release-engineering`.
- If a sibling is unavailable, supply the handoff artifact and state the remaining responsibility.

## Finish

Return the decision, artifact, counterexample, evidence and residual risk. Stop when the existing solution is demonstrably adequate, the requested model is ready for review, or a change has a tested migration and reversal plan. If authority, data, permissions or reasoning support are missing, deliver safe partial findings and a bounded unresolved question. Hold promotion on unexplained critical regressions.
