# Scope and representation

## The job

Give independent people and systems enough shared meaning to make a decision, expose the assumptions behind it and detect when a change invalidates it. An ontology makes a conceptualization explicit. Its commitments include what kinds of things exist in scope, how to recognize the same thing again, which relations are meaningful and which conclusions follow. Two sources can agree on a JSON field and disagree on every one of those commitments.

Consider a maintenance dispatcher. A procurement feed calls the invoicing vendor “provider”. Operations means the organization under contract to service a particular pump on the date of failure. Yesterday's supplier can remain liable for yesterday's work. A single current-vendor edge loses this distinction. The first useful output is an agreed question and a counterexample that defeats a plausible answer. The deliverable may be a mapping and a small local pattern.

**Investment test.** Identify the decision, consumers, cost of disagreement, frequency of change, baseline fix and maintenance owner. If one application needs a closed menu, try a governed code list. If people need multilingual navigation, try a thesaurus. If multiple sources must preserve identity through role changes, or classification must survive rule changes, prototype the smallest shared model against held-out records. Compare wrong dispatches, unresolved cases, mapping effort and time to onboard a source. Agree on a tolerable false-positive rate with the decision owner. Decline wider rollout if a simpler solution performs equally well or no steward will maintain it.

## Pick the kind of artifact along independent axes

| Axis | Choices | Practical consequence |
|---|---|---|
| Scope | Foundational or upper, cross-domain core, domain, task, application | A foundational model may distinguish continuants and processes. A task model may describe diagnosis across domains. A pump-dispatch application combines equipment and assignment concepts with local policy. |
| Strength | Glossary, code list, taxonomy, thesaurus, conceptual relation model, axiomatized theory | These are neighboring artifacts. State explicitly which links support inference. A browsing hierarchy may mix topic, part and kind. |
| Representation | Diagram or text, RDF graph, RDFS vocabulary, OWL theory, rule system, other logic | Preserve an accessible conceptual view. Specify the formal semantics separately. Turtle and JSON-LD can carry graphs with very different commitments. |
| Composition | Standalone, shared core with extensions, federated mappings, application profile | A profile narrows usage for a community. Document which restrictions are data requirements and which become logical axioms. |
| Population | Intensional definitions, named reference individuals, operational assertions | Keep modeling axioms, sample instances and live records separately versioned. A knowledge graph can contain all three. |

A label names something. A SKOS concept is an identifiable unit of thought in a scheme. An OWL class denotes a set of individuals under an interpretation. An individual can represent an actual pump, a model designation or a record depending on the question. A pump model can be an individual about which a manufacturer makes assertions. If classification of physical units is also needed, define the bridge explicitly. OWL 2 punning alone supplies no such bridge. A relational schema fixes how records are stored. A shape describes expectations over a graph. None alone settles whether two identifiers denote the same asset.
