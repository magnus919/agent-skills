# Evaluation

**Evaluation design.** Freeze asserted and materialized graphs separately. For a required entailment, use a capable reasoner on a consistent theory. For a forbidden entailment, check that the theory does not entail it under the declared regime. Proving its negation is stronger. Timeout, unsupported syntax and incomplete reasoning leave the result unresolved. Test shapes against both intended good and bad data, assert focus node, path and constraint component, and distinguish engine failure from nonconformance. Declare target selection, inference preprocessing and severity policy. Compare SELECT results using the specified set, bag or ordered semantics, RDF datatypes and language tags. Avoid comparing blank node spellings. Review [ROBOT reasoning](https://robot.obolibrary.org/reason) and [axiom differences](https://robot.obolibrary.org/diff.html) separately. A small asserted diff may have large inferred consequences.

## Local helper contracts

These small review formats are local conventions. Run the examples in SKILL.md from the skill directory. Each command supports --help. Use regular UTF-8 files up to 2,000,000 bytes each. No remote inputs, database connections or credentials. JSON objects use unique keys and integer version 1 at the root. Keep IDs unique within each roster and text fields nonblank without surrounding whitespace. Unknown fields fail. The templates are working samples. Copy them before replacing the contents.

All helpers return JSON on stdout for completed checks. Exit 0 means the declared check succeeded, 1 means a violation or unresolved comparison, 2 means invalid input or a missing dependency with a diagnostic on stderr. Keep input paths, IDs and aggregate counts within the authorized audience. The tools do not authenticate inputs, approve releases or establish a model's quality.

### Trace

The question suite declares terms, mappings, tests and questions. For each question supply id, owner, purpose, question, terms and supersedes (another ID or null). Scoping needs capability. Foundational, relationship and metaproperty need witness, decision and reviewer. Validating needs a scoping parent, a mapping ID or null with a written exemption, test, expectation and development split. Set exemption to null when bound. Keep sealed answers out of authoring files. The split check cannot detect mislabeled data. Every declared test must be used. The example reports three questions, zero issues. Removing the parent from the roster fails the link check. The expectation is a human-readable review criterion.

### Join profile

The JSON mapping template is a projection of the richer YAML agreement. Supply ordered left and right arrays of column names with matching arity, a sentinels array and cardinality 1:1, 1:n, n:1 or n:n (left to right). Interpret keys as exact CSV strings. Use unique headers. Empty, whitespace-only and sentinel components remove the entire key from matching and raise an issue. Review leading zeros, case and whitespace upstream. For each key multiply left by right frequency and sum. Compare predicted inner join size with matched left rows, unmatched rows on both sides, missing components and multiplicity histograms. Right-only lookup rows are informational. Left orphans and duplicate keys on a declared unique side fail. Conditional, time-varying and derived joins need a separate approved test.

### Answer comparison

Baseline and candidate each contain context (graph, data, inference and query version strings) and a nonempty cases array. Each case has id, status and result. Use executed with a value, or abstained or unavailable with null. The evidence template pins both contexts and provides a nonempty independent roster of id, mode and expected. Change only authorized dimensions. Both runs must name the same source snapshot. Use distinct comparisons for each data variant. Never rewrite an expectation merely to match a failing output.

Use scalar for a single non-null JSON primitive with exact typed equality. Strings, booleans, integers and decimals are distinct. Decimal comparisons retain precision and ignore trailing zeros. Preserve precision at export too. For bag, set or ordered use an array of nonempty variable-to-term objects. A term has type iri and a value string, or type literal and a lexical value string with exactly one datatype or lang. Language tags compare case-insensitively. Require valid IRIs and datatypes upstream. Blank nodes, unbound-only rows, numerical tolerance and graph isomorphism are outside this comparator. Bags retain duplicates, sets collapse them, ordered preserves sequence. Sort explicitly before relying on order.

The example exposes the inclusive-end error as newly correct after repair. The expected answer is synthetic. The comparator flags extra or missing cases and separates nonexecution from disagreement. An abstention can be appropriate but requires separate adjudication. The example succeeds only if every baseline was executed and every proposed answer matches with no extra cases. It cannot prove oracle independence.

### Impact

Supply requires as an object of up to 1,000 IDs of up to 256 characters each listing direct prerequisites. Declare leaves with empty arrays. Use qualified IDs for terms, mappings, derived facts and consumers. Starting at M-H1 reaches CQ-H1 and then dashboard. Inspect other inputs such as register for possible remaining support. A path means “review this dependency.” It never automatically retracts a fact. Cycles terminate, unknown nodes fail.

### Qualification

Run the offline suite with Python 3.10 or later. Optional tests skip when dependencies are absent. Inspect skips before reporting coverage.

~~~sh
python3 -m unittest discover -s scripts -p 'test_*.py' -v
~~~

For the full example use RDFLib 7.6.0, pySHACL 0.30.1, Owlready2 0.49 and a Java 21 runtime on PATH in an isolated environment. Run only trusted bundled fixtures. The RDF demo has six checks. Its mutant is expected to exhibit two answers. The shape test uses no inference. Four focus nodes yield one MinCountConstraintComponent violation at c on end. Removing c passes. Equal dates fail. A class target over the same untyped data then passes vacuously. The separate HermiT test uses OWL class disjointness and subclass axioms, no imports, once without and once with a contradictory instance. The first classification must include Impossible among unsatisfiable classes. The second must report inconsistency. These examples do not certify another engine or the OWL profile of a user's imports.

## Independent review

Before deployment compare consumers on identical permitted evidence and budgets. Pre-register answer tolerances, acceptable abstentions, costs and maximum harm. Stratify by source, language, population, question type and cold-start cases. Show per-group denominators, missing cases and uncertainty. Report both traffic-weighted and equally weighted groups. Include held-out questions on familiar sources, new sources and an unrelated regression set. Blind adjudicators to the preferred design where possible. Reopen a decision if a gain depends on leaked answers, missing difficult cases or unexplained loss in a critical group.
