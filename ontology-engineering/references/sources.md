# Source register

Reviewed 2026-12-13. Match recipient versions and mandates before adopting a profile. The other references link individual claims to their sources. IDs below identify the decision to revisit when a dependency or assumption changes.

| ID | Authority and locator | Decision | Limit and refresh trigger |
|---|---|---|---|
| Q1 | [Grüninger and Fox, 1995](https://eil.mie.utoronto.ca/wp-content/uploads/enterprise-modelling/papers/gruninger-ijcai95.pdf), motivating scenarios and formal questions | Derive requirements from a real decision | Revisit when users or tasks change. Example answers give bounded evidence. |
| Q2 | [Keet and Khan](https://arxiv.org/pdf/2412.13688), definitions of question types, [CLaRO](https://github.com/mkeet/CLaRO), template collections | Separate scope, design and validation evidence | Research typology and authoring aids. Record template edition when changing language. |
| M1 | [UPM NeOn](https://oeg.fi.upm.es/index.php/en/methodologies/59-neon-methodology/), scenarios, [LOT resources](https://github.com/oeg-upm/LOT-resources), ORSD, [LOT4KG](https://lot.linkeddata.es/LOT4KG/), update workflow | Select reuse and delivery path | Revisit for federation, new source or populated graph delivery. |
| M2 | [Peroni, SAMOD](https://essepuntato.it/samod/), merge and refactor steps, [XD](https://extremedesign.sourceforge.net/), content patterns | Retain a question, graph and test per increment | Rerun after composition. No universal ranking of methods. |
| M3 | [Guarino and Welty, OntoClean](https://cacm.acm.org/research/evaluating-ontological-decisions-with-ontoclean/), rigidity | Challenge inherited roles | Repeat when identity rules change. Requires practitioner judgment. |
| L1 | W3C [RDF 1.1](https://www.w3.org/TR/rdf11-concepts/), [RDFS 1.1](https://www.w3.org/TR/rdf-schema/), [OWL 2 direct semantics](https://www.w3.org/TR/owl2-direct-semantics/), class expressions and axioms | Predict consequences | Recheck profile, import closure and reasoner support after engine changes. |
| L2 | W3C [SHACL](https://www.w3.org/TR/shacl/), targets and reports, [SPARQL 1.1](https://www.w3.org/TR/sparql11-query/), solution sequences | Distinguish conformance from answers | Retest preprocessing, duplicate handling and empty targets on upgrades. |
| A1 | W3C [SKOS](https://www.w3.org/TR/skos-reference/), §10, [SSSOM paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9216545/) | Choose crosswalk direction and provenance | Review both schemes and exact-match closure whenever definitions drift. |
| A2 | [Carriero et al.](https://arxiv.org/pdf/2011.12599), §§4.1–4.2, [OBO principles](https://obofoundry.org/principles/fp-000-summary.html) | Balance direct adoption, patterns and maintained modules | Project practice and community policy. Recheck rights and upstream lifecycle. |
| E1 | [NIST lifecycle evaluation](https://www.nist.gov/publications/towards-ontology-evaluation-across-life-cycle), five dimensions, [EU ePO](https://docs.ted.europa.eu/epo-home/methodology2024.html), 2024 workflow | Separate verification, validation and publication | Revisit decision rights for each deployment. |
| E2 | [OntologyBench](https://arxiv.org/pdf/2612.10226), Tables 7–9, [AutoOntologyBench](https://arxiv.org/pdf/2611.27734), Table 2, [EvoOntology](https://arxiv.org/pdf/2609.15779), Table 5 | Test incremental value and repairs on withheld tasks | Provisional study results. Refresh on paper revisions or a new workload. |

The worksheets, helper formats, examples and capability rubric are local design choices. No third-party corpus is bundled. Before reusing an external artifact, record its license, immutable version, attribution, modifications and distribution rights. An article describing a resource does not grant permission to redistribute it.

NVIDIA Auto Ontology is distinct from AutoOntologyBench. See [discovery evidence](automated-discovery.md) for the pinned library and test sources. Source inspection alone establishes no deployment or accuracy result.
