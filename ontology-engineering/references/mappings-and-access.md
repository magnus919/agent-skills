# Mappings and access

## Applied evidence • domain questions across operational sources

**Historical counterweight.** [Statoil / Optique, §§6–8](https://ora.ox.ac.uk/objects/uuid%3Ac077fe8d-7517-4a4c-b6a1-a87f517f91d6/files/mb397af762843355a7db3173cd2bc61b5) collected geologists’ information needs. Interviews identified six areas beyond the initial catalog. Start with actual questions, bootstrap candidate classes and mappings from tables and keys, then have geologists check the vocabulary against work outside the catalog. Rewriting a domain query via ontology axioms and unfolding mappings into source queries transfers complexity to an integration layer. Measure whether each question is expressible, maps to available data, executes acceptably and can be formulated by its intended user. Compare generated plans with existing access paths. The paper's user exercise involved three participants and 27 tasks. Treat it as evidence of feasibility under those conditions.

**Four separate records.** The [Eifrem talk](https://ai.engineer/talks/VGN22pPpb-8-thinner-agents-on-smarter-substrate-ontology-based) and [Neo4j article](https://neo4j.com/blog/agentic-ai/enterprise-knowledge-layer/) are one commercially interested source family. The following design adds an explicit evidence record and can live in tables, structured files or graphs.

1. Domain definition D1 specifies who qualifies, under which rule, with examples and owner.
2. Technical inventory T1 describes physical tables, API operations, key spaces, versions and service constraints. A physical catalog answers what exists and where.
3. Mapping M1 links D1 to T1 by purpose, grain, formula, authority and time. A semantic layer can expose this through governed metrics or executable interfaces without adopting formal logic.
4. Evidence E1 records invocation, data snapshot, mapping revision, policy, result and independent review. It can challenge M1. It cannot independently change D1.

A conceptual model communicates the domain reading. A logical design expresses predicates, constraints and inference. Physical design selects storage, indexes, APIs and refresh strategy. A governed registry can resolve a deterministic lookup, graph storage can support connected traversals, retrieval can supply narrative evidence, and a portable bundle can deliver a reviewed snapshot. None requires importing a foundational ontology.

**Binding review.** Profile key uniqueness, repeated keys by period, null and sentinel frequencies, unmatched keys in both directions, multiplicities, unexpected domain codes, date boundaries, units and formula components. Compare numerator and denominator before and after each join. Look for zero-match losses as well as duplication. A many-to-many link may require a bridge with explicit allocation or a membership query. DISTINCT can hide losses. Record optionality and validity per source. Preserve ambiguity when the join key is insufficient. If inspection is unavailable, mark the binding unverified and supply a minimal read-only test. Do not expose private examples to outside tools.

For many-to-many cases specify bridge grain, allocation, aggregation and duplicate policy. For metrics add population, cutoff, numerator, denominator, exclusions, rounding, unit conversions, zero handling and tolerance. Record source-specific classifications and conditional exceptions independently. Keep contradictory evidence accessible to authorized reviewers.
