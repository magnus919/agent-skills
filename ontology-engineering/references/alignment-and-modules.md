# Alignment and modules

**Alignment procedure.** Match labels and definitions, then neighboring concepts, granularity, category, examples, temporal scope and intended use. Put candidates in a review queue. Compare extensions in both directions using a source-only example and a target-only example. A finite sample can refute equivalence but cannot establish universal equivalence. Reserve owl:sameAs for individual identity, equivalentClass for coextension in the intended theory, and subClassOf for directional inclusion. For concepts, SKOS exactMatch is symmetric and transitive, so examine chains across third schemes. closeMatch is symmetric without transitive propagation. Use broadMatch from a narrower source to a broader target, narrowMatch in the other direction. Use a qualified transformation for splits or conditions. Preserve “unresolved” as an outcome. Record justification apart from the relation, as in [SSSOM](https://mapping-commons.github.io/sssom/dev/mapping-justifications/).

**Federation.** Give each module a published signature of public terms, questions guaranteed, imported versions, extension points, maintainer and compatibility policy. Keep bridges independently switchable. Run tests on modules alone, paired with bridges and in the full closure. Investigate new entailments over old public terms, accidental equivalences, empty classes and cycles in the build graph. Local consistency does not guarantee joint consistency. A finite regression suite is bounded evidence, short of a proof of conservative extension.

**Worked alignment.** Sales counts an account with an open opportunity, finance counts a billing party on a posted invoice, and support counts a person entitled to service. A prospect, a third-party payer and a family member defeat the three pairwise collapses. Prefer role-specific membership conditions linked to parties where identity evidence permits. Preserve accounts as separate records. Report counts by explicitly named population, as-of date and grain. Escalate a demand for one company-wide figure to the decision owner with overlap counts and exceptions.

## 5 • Reuse and alignment decision

Candidate URI / publisher / edition / license and redistribution / mandate / profile / import closure / maintainer / last review / local fallback.

| CQ | Candidate term and definition | Local concept | Direction and relation | Source-only witness | Target-only witness | Entailment changes | Decision and rationale |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Record reference, import, extraction, bridge, extension or rejection. For crosswalks add mapping justification, author, reviewer, date, confidence basis, unresolved disagreement, reversible transform and chain impact. Require a separate check for individual identity.
