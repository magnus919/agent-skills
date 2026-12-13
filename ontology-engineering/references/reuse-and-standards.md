# Reuse and standards

## Standards and reuse field guide

No universal ontology deserves automatic import. First identify a required exchange profile or a consuming community. Separate languages, published vocabularies, domain models, tooling conventions and local policy. Check the exact edition the recipient supports.

| Need | Starting point | Fit question or exclusion |
|---|---|---|
| Graph identity and interchange | [RDF 1.1](https://www.w3.org/TR/rdf11-concepts/), [JSON-LD 1.1](https://www.w3.org/TR/json-ld11/) | Do identifiers, language tags, datatypes and graph boundaries survive round-trip? Pin reviewed contexts locally. Blank nodes are unsuitable as durable inter-system IDs. |
| Typing, inference, validation and queries | [RDFS](https://www.w3.org/TR/rdf-schema/), [OWL 2](https://www.w3.org/TR/owl2-overview/), [SHACL](https://www.w3.org/TR/shacl/), [SPARQL 1.1](https://www.w3.org/TR/sparql11-overview/) | Which conclusions and violations must the consumer actually detect? Record engine and supported subset. |
| Multilingual labels, broader topics and crosswalks | [SKOS](https://www.w3.org/TR/skos-reference/) | Use one preferred label per language per concept at most. Separate alternate and hidden forms. Use broaderTransitive for closure. A broader link alone need not express class inclusion. |
| Evidence, catalogs, runtime lineage | [PROV-O](https://www.w3.org/TR/prov-o/), [DCAT 3](https://www.w3.org/TR/vocab-dcat-3/), [OpenLineage](https://openlineage.io/docs/spec/object-model/) | Model who derived what through which activity, distinguish dataset from distribution and service, and connect job/run/dataset events. Lineage cannot prove two columns have equivalent meaning. |
| Virtual relational access | [R2RML](https://www.w3.org/TR/r2rml/) | Specify logical tables, subject generation, predicates, object maps and referencing joins. Validate null suppression, composite keys and multi-row expansion. A correct mapping syntax cannot establish source authority. |
| Organizations and intervals | [ORG](https://www.w3.org/TR/vocab-org/), [OWL-Time](https://www.w3.org/TR/owl-time/) | A membership can qualify a role in an organization. A service contract need not be membership. Interval relations do not decide a local handover convention. |
| Observations and quantities | [SOSA/SSN](https://www.w3.org/TR/vocab-ssn/), [QUDT](https://www.qudt.org/) | Separate sensor, observation, property, feature of interest, result and unit. Test observation time against ingestion time. |
| Geography | [OGC GeoSPARQL](https://www.ogc.org/standards/geosparql/) | Separate feature from geometry. Verify coordinate system, axis order and implementation support for needed predicates. |
| Cross-domain categories | [BFO 2020 artifacts](https://github.com/BFO-ontology/BFO-2020) | Consider where the community already shares the upper model. Try mapping a process, enduring object and role. Reject unnecessary commitments or incompatible identity criteria. |
| Domain integration | [CIDOC CRM](https://cidoc-crm.org/), [FIBO](https://spec.edmcouncil.org/fibo/), [OBO Foundry](https://obofoundry.org/principles/fp-000-summary.html) | Explore cultural heritage events, financial instruments or relevant biomedical vocabularies respectively. OBO is a community of resources. Check each module individually for scope, governance, dependencies and permissions. |

**Reuse experiment.** Shortlist by mandate and domain first. For each candidate identify exact URI, edition, module, license, steward, definition, hidden entailments, identifier stability, localization, dependencies, supported profile, change cadence and exit path. Mark each critical question supported, needs extension, conflicts or unknown. A mandatory conflict overrides attractive aggregate coverage. Compare direct term reference, declared import, extracted module, mapping and local extension. Referencing an IRI does not load its axioms. Importing an ontology brings its logical dependencies. Extracting a subset requires stating which consequences it preserves and testing those claims. Preserve upstream attribution. Keep local bridges separate and replay the same fixtures before every dependency upgrade.

## Reuse lab • choosing what to inherit

[Carriero and colleagues, §§4.1–4.2](https://arxiv.org/pdf/2011.12599) compare two projects whose different choices make sense once the consumers are named.

**OpenCitations.** A bibliographic data model can use selected terms from established vocabularies with links back to their defining resources. This reduces imported material. It leaves the consumer responsible for knowing which external definitions and entailments apply. Test a citation query offline using the distribution as shipped. If the answer requires an undeclared dependency, package the necessary slice where permitted, declare the dependency or narrow the guarantee.

**ArCo.** Cultural heritage descriptions evolve across heterogeneous cataloging practices. User stories become competency questions and constraints. Reusable patterns, local identifiers and explicit alignments support a modular design. Recheck consistency and question coverage through each iteration. This carries a continuing cost of maintaining local terms and bridges, justified only where direct adoption would lose needed distinctions.

## Industrial reuse decision for CQ-H1

The [NIST Industrial Ontologies Foundry proof of concept](https://www.nist.gov/publications/industrial-ontologies-foundry-proof-concept-project) explains the coordination problem across manufacturing disciplines. The [manufacturing ecosystem paper](https://www.frontiersin.org/journals/manufacturing-technology/articles/10.3389/fmtec.2024.1331197/full) describes maintenance work before release. The inspected [IOF repository](https://github.com/iofoundry/ontology) now marks Maintenance released and describes a BFO-based Core. Use the paper for design rationale and the versioned project artifact for current adoption decisions.

For pump dispatch, evaluate the Maintenance module before inventing a maintenance vocabulary. Find definitions for the maintained item, performed work, planned work and responsible party. Require a separating case where the organization that performed a repair differs from the one contractually responsible. Check whether the module distinguishes both, whether the role is qualified in time and whether importing Core changes local classification. If these checks fail, reuse compatible terms and keep a local assignment bridge. Retain the relational control. No IOF import or term-level conformance was tested here.
