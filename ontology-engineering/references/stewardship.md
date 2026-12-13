# Stewardship

## Running the practice

**Public program.** In [ePO](https://docs.ted.europa.eu/epo-home/methodology2024.html), bring use cases and requirements into a conceptual UML review, then check modeling conventions and produce formal artifacts including OWL and SHACL. Compare the artifact against the requirements and obtain a separate publication decision. For a smaller project, a labeled sketch and a test table can support the same handoff. Preserve dissent and explicitly link each formal constraint back to the accepted reading.

**Community ontology.** [OBO principles](https://obofoundry.org/principles/fp-000-summary.html) connect scope, definitions, reuse of relations, identifiers, maintenance and responsiveness. The [COB import workflow](https://obofoundry.org/COB/odk-workflows/UpdateImports/) illustrates tracking selected terms and regenerating imports. Review removed labels, obsolete dependencies and inferred hierarchy shifts before accepting refreshed modules. [ODK](https://github.com/INCATools/ontology-development-kit) is one project automation approach. These conventions carry local authority within their ecosystem.

**Publication policy.** Keep stable term IRIs, ontology identity and immutable version identifiers distinct. Serve human documentation and machine artifacts, declare media types, provide examples and a changelog, check resolution from outside the authoring environment and preserve archived releases. Follow [Web publication practices](https://www.w3.org/TR/dwbp/) and compare [OBO term stability](https://obofoundry.org/principles/fp-019-term-stability.html). For a spelling correction keep identity and previous search labels where useful. For changed meaning mint a successor, retain a deprecated record and explain whether replacement is exact, conditional, one-to-many or absent. Never reassign a retired identifier to an unrelated concept.

**Change review.** Measure the impact on terms, mappings, inferred types, constraints, results, cached answers and downstream decisions. A new subclass can change an aggregate. A new shape can reject previously published data. A label change can break a consumer joining on text. Publish compatible and breaking changes against explicit consumer contracts. Stage dual reads, canary representative consumers, compare results, and rehearse restoring the prior model, mappings, indexes and materializations together. Escalate historical decisions that cannot be reversed automatically.

**Operational measures.** Report fraction of in-scope questions expressible, answerable with available evidence, correctly answered and correctly abstained on separately. Give counts and denominators. Track unexplained answer flips per consumer, false identity merges in an adjudicated sample, unresolved mapping age, stale dependencies, time to resolve proposals, query latency and review effort. Stratify by domain and language. A large class count is a poor measure of usefulness.

## From ontology release to populated graph update

[LOT4KG](https://lot.linkeddata.es/LOT4KG/) extends LOT to cover knowledge graph construction and subsequent evolution. A team publishing a vocabulary can stop at its tested release. A team serving a populated graph also owns the connection between a particular model, source data, mappings and the state available to consumers. Use the following local change procedure.

| Trigger | Inspect first | Required evidence before serving |
|---|---|---|
| The ontology changes while rows stay fixed | Re-evaluate affected terms, mappings, profiles, imports and entailments. | Compare old and new answers on identical rows. Confirm intended type changes and unchanged controls. |
| Data changes while meaning stays fixed | Inspect additions, corrections and deletions, identity joins and dependent inferences. | Reconcile source deltas to graph deltas. Verify withdrawal, alternate support and unaffected records. |
| A mapping changes while both endpoints stay fixed | Compare both transformations over a frozen source snapshot. | Inspect lost and multiplied records, generated identifiers and the questions whose answers moved. |
| Several inputs move together | Freeze old and new tuples. Where compatible, vary one factor at a time. | Record inseparable changes explicitly. Verify the combined candidate against the old release and independent expectations. |

For CQ-H1, a late correction to an end date can remove North's coverage with no model change. Conversely, making end dates inclusive changes coverage on unchanged data. These need different owners and rollback actions. Publish a manifest binding model, imports, mapping, source snapshot, shapes, graph materialization, query set and run identifiers. Keep the prior compatible tuple available. Check a consumer-facing query after cutover and after a rollback rehearsal.
