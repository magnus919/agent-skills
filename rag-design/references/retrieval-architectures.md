# Retrieval architectures

Choose by observable information need. [Research log](research-log.md) gives
the source boundaries for the named methods and projects.

| Workload | Representation and retrieval | Failure to test |
|---|---|---|
| Error code, clause number, name, or literal quote | Exact lookup, normalized aliases, or a lexical index such as BM25 | Tokenization of identifiers and language-specific stemming |
| Paraphrase or conceptual match | Embed passages and queries, retrieve nearest neighbors, hydrate source spans | Weak handling of identifiers, fine distinctions, and missing relevant chunks |
| Mixed lookup and paraphrase | Run lexical and dense branches in the same authorized scope, fuse by rank or calibrated scores | One branch floods the pool or fusion buries unique evidence |
| Relationship or multi-hop question | Resolve a seed entity, traverse typed and scoped edges, recover supporting spans | Entity collisions, missing or spurious edges, and paths that cross permissions |
| Corpus-wide themes | Produce evidence-linked summaries by authorized collection or community, aggregate with coverage checks | Old reports, hidden source contributions, uneven coverage and high query cost |
| State at a historical date | Query fact validity and, if relevant, when it was recorded | Superseded facts treated as current, or current ACLs confused with historical state |
| Chart, drawing, scanned page, or demonstration | Retrieve relevant pages, regions, or time slices with text and/or visual representations | Correct document with wrong figure, axis, unit, region, or timestamp |

## Vector and hybrid

Preserve headings and source offsets during chunking. Split at semantic or
document structure boundaries where practical. Compare passage sizes and
overlap on real evidence locators. Retrieve small fragments and expand
to authorized parent context only when needed. Deduplicate adjacent chunks
and repeated versions before spending the context budget.

Run an exact similarity baseline on an authorized sample to measure loss
from approximate nearest-neighbor search (ANN). Report candidate recall
before reranking and after context packing. Selective ACLs can reduce ANN
candidate yield even when all returned results are correctly authorized.
Compare iterative scans, scoped indexes, partitions, and exact search on
selective subsets. Fuse rank lists with reciprocal rank fusion when branch
scores are incomparable, or learn and verify a score calibration. A
cross-encoder can improve ordering of candidates it receives. It cannot
recover evidence absent from the pool and adds cost and data exposure.

## Graph and temporal

A graph can be curated, imported from authoritative systems, or extracted
from documents. Prefer typed edges, canonical entity IDs, a resolution
strategy, and source-backed claims. Graph retrieval includes distinct paths:

- **Local traversal** seeds from entity lookup, text, or vectors, then expands
  bounded typed edges. Track each hop and hydrate supporting spans.
- **Global synthesis** can use Microsoft GraphRAG-style community reports with
  aggregation. Compare to collection-wide lexical or hierarchical summaries
  before paying for entity extraction and community rebuilding.
- **Hybrid graph retrieval** can combine local entity evidence, broader
  relationship evidence and ordinary passage retrieval, as in LightRAG.
  Evaluate scopes, update behavior, and deletion for the actual build.
- **Temporal state** associates assertions with a valid interval and a
  recorded interval when historical reconstruction matters. Graphiti
  illustrates temporal edge invalidation. A relational event or fact table
  may suffice for the same query contract. Distinguish current best knowledge,
  historical state, and the state known at a past decision time.

Cap path depth, branching, and subgraph size. Entity summaries, property
values, node existence, edge existence, and counts can each disclose data.
An extracted edge is a candidate assertion with provenance and possible
contradictions. If graph enrichment fails, keep authorized source retrieval
available and represent the lost capability in the response.

For measurement streams, date-aligned evidence, and forecasting, see
[Temporal RAG](temporal-rag.md).

## Multimodal

Model the query, index, evidence, and generator modalities separately. OCR,
layout parsing, captions, and transcripts supply searchable text. Preserve
reading order, cells, page coordinates, original assets, and timecodes.
For layout-dependent inputs compare that baseline with native page or image
retrieval. ColPali encodes page images into multiple vectors and scores
matches through late interaction. This is a page retrieval pattern.
MuRAG is an example of retrieval plus generation over image and text.

Use native evidence where the answer depends on a figure or scene. Send a
vision-capable model the narrowly authorized crop or page and relevant text.
For audio/video, time-align transcripts and sampled frames, then verify the
answer against the original segment. Avoid citing a caption as proof of a
number or spatial relationship it never contained. Track rendition,
resolution, region, time range, and provenance, and measure storage and
inference cost independently. Route tabular computations to an authorized,
typed query when exact aggregation is required.

## Orchestration

A fixed pipeline is a useful control for most comparisons. Route by workload
when queries actually require different evidence. Agent-directed retrieval can
decompose a multi-hop question or refine a weak evidence set. Give every
subquery the same authenticated scope, maximum hop/call and spend budgets, and
an evidence sufficiency or abstention rule. The model may propose retrieval
but policy controls the eligible data and all write actions. Record which
branch contributed each citation and compare to the fixed baseline by category.

## PostgreSQL 19 locale regression for lexical and hybrid retrieval

Before upgrading, inventory the database locale provider, text-search
configuration, `pg_trgm` indexes and stored `tsvector` values for each
retrieval path. PostgreSQL 19 uses the database locale provider for
character classification during full-text search and trigram parsing. For an
affected `pg_upgrade` path, rebuild those search indexes and recompute
stored vectors before judging retrieval quality.

Freeze a query set with non-ASCII names, case and accent variations, common
language terms, and exact identifiers. Test tokenization and candidate IDs
in the PostgreSQL lexical branch, then test merged ranks and expected
citations. A stable aggregate score can hide a language-specific regression.
Keep an out-of-scope document with an exact match in the fixture and verify
that authorization prevents it from entering either branch and the fused
results. Compare ranked results, access decisions, and index validity
separately. Record locale, configuration, rebuild steps, and results in the
upgrade evidence. The lexical behavior is exercised in the
[catalog qualification fixture](../../tests/postgres/qualify_assurance.py).

Source [PostgreSQL 19 migration notes](https://www.postgresql.org/docs/19/release-19.html#RELEASE-19-MIGRATION).

## Retrieve an applicable business definition

For “revenue by region”, resolve two choices separately. Which amount (gross invoices or recognized revenue) and whose region (payer or buyer)? In the [sales exercise](../../ontology-engineering/references/automated-discovery.md) the region changes while gross revenue stays constant. A higher similarity score cannot settle either choice.

1. Derive authorized sources, tenants, rows (including regions) and fields from current policy. Enforce row policy before retrieval, joins and aggregation even for unqualified requests. Use the policy's region key independently of the requested reporting dimension. If the policy binding is unknown, stop. Apply the same bounds to graph hops, snippets, citations and cached results. Reject an East-only reader's West request even on a cache hit. Key caches by scope, policy and claim revision and recheck on read. Require evidence that every contributing row and output field remains authorized. Discard unverifiable or mixed-scope hits and recompute within current grants. Filtering an already aggregated total cannot remove unauthorized contributions.
2. Match aliases to candidates. Filter by requested purpose, jurisdiction, effective time, grain and current approval for that use. Separate historical applicability from permission to use a revision today. Exclude expired, disputed or revoked claims from executable context. Evict affected entries when sources or grants change.
3. Rank within the eligible set. Use an approved default only within its scope. If qualified meanings still disagree, ask the smallest distinguishing question. If none qualify, report the gap without revealing restricted alternatives. Retrieve again after clarification.
4. Pack claim ID, revision, definition, units, source binding, join direction, grain, constraints and evidence pointer together. Drop redundant examples first. If essential qualifiers cannot fit, narrow the request or stop. Check the executed request actually used the chosen role.

Test authorized recall against the exact eligible set. Include a more similar expired distractor, a conflicting valid definition and a revoked cached answer. Verify denial from access traces separately from relevance.
