# Follow a change beyond the diff

Build a table of root, immutable revision, generated inputs, resolved dependencies, supported runner image, effective principal, contract, consumer and owner. Compare the table to build receipts. Include schemas, generated clients, asynchronous messages and deployment order. Record unknown consumers explicitly.

Draw edges from each evidence input to its dependent claims. When an input changes, walk downstream with a visited set, including unchanged consumers. Reuse independent evidence only if its recorded inputs and validity conditions match. For rolling changes test old/new and new/old where reachable, plus baseline and target pairs. Record impossible combinations with rollout justification. Verify a user-visible invariant on each reachable edge.
