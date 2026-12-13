# Worked cases

**Try this museum case.** An accession record lists a pair of shoes. One shoe is on loan. An old catalog represents the pair as one item. A new conservation system records each component separately. Ask “How many acquisitions?”, “How many objects physically remain?” and “Which component has a condition report?” A single equivalence between the record and each shoe collapses identity. Preserve the accession event, catalog record, collection unit, two components and loan interval. Link reports to the observed component. Ask whether a replacement lace changes the identity of the component, whether pair membership can change, and whether the acquisition count has adequate evidence. This exercise is original and makes no claim about ArCo's deployed encoding.

## Maintenance handover

The signed register is authoritative for documented coverage. A dispatcher asks which provider covers pump P on 1 January. The invoicing vendor is irrelevant. CQ-S1 requires a date lookup. CQ-R1 establishes that dropping assignment identity can cross-pair providers and assets. CQ-H1 tests the transition.

~~~text
pump P ← asset — assignment a — provider → North    [2025-01-01, 2026-01-01)
pump P ← asset — assignment b — provider → South    [2026-01-01, 2027-01-01)
pump P ← asset — assignment c — provider → UnknownEnd   [2025-06-01, ?)
~~~

M-H1 links a signed line to its provider at the relevant date. The bundled CSV models only the projected lookup from provider code to label. It omits historical revisions. The source field assignments.provider_id is projected as provider in the assignment CSV, joined to id in the provider CSV. In this synthetic lookup only, code 02 resolves to ex:South. In the graph, coversAsset is expressed as ex:asset and namesProvider as ex:provider. The example IRIs are fixed identifiers, independent of subsequent label edits. The Turtle fixture represents the four assignments after lookup, including an unrelated valve. Preserve assignment identity through the transformation. The shape failure for c prevents treating the feed as complete. The separate missing-end query keeps this exception visible.

A query using an inclusive end returns North and South. The approved half-open interpretation returns South alone among documented intervals. A separate overlap adds Backup and must trigger review. Do not dispatch on the basis of this example. A corrected query still needs disposition of c, authority confirmation and a held-out late-correction case. Hold operational promotion pending those decisions. If a new version drops coverage, restore the prior compatible mapping, graph and query together and replay the boundary.

## Multilingual navigation

A library needs English “bank” and French “banque” for a financial institution, plus English “bank” and French “rive” for the side of a river. Give the two concepts distinct IDs and disambiguating scope notes. Keep language tags. Test that searching the English homonym offers both readings and that selecting the river concept returns only its intended French label. A thesaurus suffices. Do not infer that one institution is part of a river.

## A registry that wins

A team wants quarterly enterprise wins within 30 days of opening, counted once per mature opportunity. A lookup of an approved view and a reviewed metric already covers the task. Freeze the cutoff. Exclude immature opportunities and late wins. Test both components independently.

| Variant | Q2 wins / mature | Q3 wins / mature | Decision |
|---|---|---|---|
| Reviewed snapshot | 12/40 | 8/40 | Retain registry |
| Obsolete view omits one Q2 winner | 11/39 | 8/40 | Reject stale binding |
| Current release with one Q3 win lost | 12/40 | 7/40 | Investigate source change |

These synthetic counts illustrate two distinct faults. A fresh release can still hold bad data. Require a separately reviewed source snapshot before restoring a record. An ontology adds little unless consumers need a shared definition across conflicting systems or new inferences.
