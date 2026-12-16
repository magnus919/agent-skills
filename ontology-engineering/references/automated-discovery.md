# Discover relationships in operational systems

Start with one question that changes a decision. If an approved report already answers it at the right grain and date, reuse it. Discovery is useful when competing sources answer differently.

1. Freeze the source revision, eligible population, purpose, access boundary and independent expected decisions. Keep validation questions out of discovery inputs. Use authorized aggregate profiles locally. Strip query literals, comments, credentials and sensitive samples before sharing any evidence.
2. Inventory declared keys and constraints, dictionaries, column descriptions, existing metric models, business policies and historical joins. Preserve origin and effective date. A dashboard copied from a query is the same evidence lineage. Frequency measures use among logged consumers and can perpetuate obsolete policy.
3. Propose competing readings. Label each statement declared, observed, inferred or adjudicated. Record both directions, multiplicity, identity scope, grain, nulls and applicable time. For each candidate count eligible rows, missing keys, unique matches, orphans and multiple matches. Compare distinct value overlap with an unrelated column of similar range. Small integer domains can match by accident. A capped sample supports a hypothesis only.
4. Find a witness where the alternatives disagree. Ask the responsible owner to select a definition for this use or preserve the dispute. Retain dissent and counterexamples. Reject a disproved claim with reasons. Missing evidence leaves the proposal unresolved.
5. Publish only a reviewed revision within its approved scope. Resolve access separately on each use. On expiry, changed lineage or withdrawn support, suspend affected claims, invalidate dependent caches and reopen decisions. Reprofile and replay independent examples before a fresh approval. Restore a previous revision only if its sources and authority still hold.

## Sales exercise

Load `fixtures/sales.sql` in an empty in-memory SQLite database. Run
`python3 -m unittest discover -s ontology-engineering/scripts -p test_sales.py` from the catalog root.
Use `templates/relationship.md` for the completed payer record.

For tenant A, sale 1 bills West for 100 dollars purchased by East. Sale 2 bills East for 40 dollars purchased by West. Both paths cover every sale. Ask whose region governs before answering. Gross totals stay at 140 dollars under either reading. Recognition totals 100 dollars. Joining lines repeats the first invoice and yields 240 dollars. Ignoring tenant adds a false North match worth 40 dollars.

Switching from payer_v1 to payer_v2 silently substitutes buyer. Compare regional components even when grand totals agree. Add a marketplace sale with no payer and report its seven dollars as unresolved. Separately rehearse an expired quarter approval and an East-only reader asking for West. Withhold the expired definition and deny unauthorized retrieval including cached results. Those last two checks require a policy-aware runtime. The SQLite tests cover only the data contrasts. Reserve different rows for blind validation.

## Implementation evidence

NVIDIA's [Auto Ontology overview](https://github.com/NVIDIA/auto-ontology/blob/8a808a42fae7bf928aa83ed25487c8d4ccef9d95/README.md) describes drafting from operational context and expert certification. Its [relationship tests](https://github.com/NVIDIA/auto-ontology/blob/8a808a42fae7bf928aa83ed25487c8d4ccef9d95/auto_ontology/semantic/tests/test_semantic_fk.py) illustrate chance comparisons and capped evidence. These are implementation examples. Neither confirms the intended business role. The review states here are a suggested local policy.
