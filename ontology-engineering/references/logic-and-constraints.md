# Logic and constraints

## Logic, validation and retrieval

Use the [OWL primer](https://www.w3.org/TR/owl2-primer/), [profiles](https://www.w3.org/TR/owl2-profiles/), [SHACL](https://www.w3.org/TR/shacl/) and [SPARQL](https://www.w3.org/TR/sparql11-query/) as different contracts.

| Proposed change | Consequence to predict | Review or repair |
|---|---|---|
| Set domain of hasProvider to Pump | Every subject using it is inferred to be a pump. Adding a second domain implies both types. | Try a building as subject. Choose a broader predicate, scoped restriction or shape. |
| Require some provider in OWL | A model may satisfy existence without a named triple in the feed. | Require a recorded value using SHACL minCount on explicitly targeted nodes. Count targets to catch empty validation. |
| Make provider functional | Two named values may be inferred equal. Distinct names alone do not force difference. | Test explicit difference and consistency. For duplicate submissions use a graph count or source check. Graphs collapse duplicate triples. |
| Disjoint classes with a shared subclass | That subclass may be unsatisfiable while the ontology remains consistent. Asserting an instance can make it inconsistent. | Check consistency first, then named unsatisfiable classes. Isolate a justification and retest imported axioms. |
| Restrict all values to ApprovedProvider | An asset with no values can satisfy the universal restriction. | Add an existential when existence is intended. Test completeness separately. |
| Infer identity from similar labels | Identity propagates statements across names, including conflicting history. | Keep an evidence-bearing candidate mapping until identity is justified. |
| Treat no query row as falsity | A missing source, filter datatype error, wrong graph or absent entailment can each yield no answer. | Use a positive control and explicit coverage test. Separate absence in a snapshot from logical negation. |

**Choosing expressivity.** Start with the weakest language that preserves required distinctions. RDFS supports hierarchy and typing. Consider OWL 2 EL for large classification hierarchies, QL for query rewriting over relational data and RL for rule-oriented processing. Check the actual constructs and engine coverage. Full OWL 2 DL buys expressivity under global restrictions, with potentially expensive reasoning. For example, check property simplicity before using cardinalities on transitive relations. Benchmark the real import closure, update cadence and consumer query mix. A SPARQL property path is a traversal, with no general guarantee of OWL inference.

## Read the commitments side by side

~~~turtle
@prefix ex: <https://example.org/service/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
ex:assignment7 a ex:Assignment .
ex:Assignment a owl:Class .
ex:Organization a owl:Class .
ex:provider a owl:ObjectProperty .
ex:Assignment rdfs:subClassOf [
  a owl:Restriction ; owl:onProperty ex:provider ;
  owl:someValuesFrom ex:Organization
] .
ex:Recorded a sh:NodeShape ; sh:targetClass ex:Assignment ;
  sh:property [ sh:path ex:provider ; sh:minCount 1 ; sh:nodeKind sh:IRI ] .
~~~

The class restriction requires some organization in every model for each assignment. No specific organization is named here. The shape independently requires a recorded IRI, so assignment7 fails on this asserted graph. A literal fails the node-kind check. A named provider without organizational evidence can pass the shape. If documented membership matters, specify the required evidence and inference preprocessing. Keep shapes separate from the OWL input in production.
