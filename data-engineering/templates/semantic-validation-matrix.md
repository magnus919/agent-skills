# Semantic checks at pipeline boundaries

Choose the workload before designing checkpoints. A one-off answer needs a reproducible input and decision receipt. A migration needs per-source reconciliation plus cross-source checks before cutover. A recurring pipeline also needs drift monitoring, replay keys and a rollback version.

For every boundary derive the expected key multiset and allowed dispositions independently from the input. Full-outer-compare to actual outputs and exception records, including missing, extra and duplicate keys, wrong dispositions and parent-child multiplicities. Require a failure when all rows of one required class vanish, even if no outputs remain.

Copy this table per stage. Freeze the source snapshot, grain, expected exclusions, owner and allowed tolerance before a pilot. Compute expectations from independent raw evidence, avoiding the transform’s parser or lookup table.

| Boundary | Failure | Independent check | Injected control | Action |
|---|---|---|---|---|
| Extract → parse | Date becomes null | For each source date expected to parse require a non-null parsed date equal to the independently decoded source date by key. Check missing, invalid and unsupported dates against their independently specified null or exception dispositions | Replace one supported date with a null output | Quarantine affected keys and inspect format |
| Parse → classify | Rare category disappears | Compare each expected source key and its actual output class against the independently approved map of raw codes including unknowns | Overwrite a known in-kind output with cash, then separately drop every in-kind row | Hold affected partition |
| Classify → ledger | Direction reverses | Compare signed minor units by transaction ID, stable posting line ID, destination and currency against authorized source convention | Swap equal opposite amounts across two lines within one transaction and currency, then separately across two single-line transactions | Block posting even if net agrees |
| Join → decision | Caller inherits payer role | Compare effective payment edges and fan-out per order | Corrupt the output payer edge with a distinct caller while keeping the payment fixed | Stop handoff and refer meaning to ontology-engineering |

For each row record input and output versions, checker version, actual mismatched keys, expected and observed control results, disposition, reviewer and replay locator. Hold line-level certification if independent line identity cannot be established. Apply value comparisons only where the contract expects a value. Test allowed exceptions as passing controls and missing exception records as failures. Use nonempty fixtures with known distinct values. A changed input caller with an unchanged payer is a passing contrast. Require clean controls to pass and defective ones to fail for the intended reason. A checker crash leaves coverage unknown.

Persist accepted, rejected, quarantined and pending keys separately. On retry bind the same source, mapping and validator revisions. Reconcile the sink before resuming. Requalify changed dependencies on held-out records before downstream reuse. Send fixture design to data-cleaning and validator assessment to qa-methodology. Publish only under the agreed completeness policy.

Attach the run receipt to the matrix. Record the comparison scope and validator revision per attempt. A matching roster may include pending or quarantined rows. Apply the completeness policy separately before publication.
