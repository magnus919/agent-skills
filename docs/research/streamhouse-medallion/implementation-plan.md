# Implementation plan for the continuous data references

[Research index](README.md) · [Catalog assessment](catalog-fit.md) · [Qualification evidence](qualification.md) · [Client pilot](client-pilot.md)

## Outcome

Add two focused references to existing skills. A design request about continuously refined data should reach the architecture guidance. An engineering request about late changes, a mutable change feed, or stale reader-visible state should reach the implementation guidance. Scheduled ETL, warehouses, CDC, recovery, and the other established practices retain their existing reference routes and case IDs. Use Streamhouse as a discovery term and keep the guidance independent of vendor branding.

The research qualification is the input to this plan. It supports transferable methods and a pinned local table exercise. Client discovery and relative answer quality need a pilot on the candidate. Distributed connector instructions and independently installed operational skills are separate decisions with their own qualification.

## Proposed changes

| Owner | Proposed reference and route | What an agent should produce |
|---|---|---|
| [data-architect](../../../data-architect/SKILL.md) | Add `references/continuous-data-products.md`. Link from its reference table and the lakehouse and streaming sections of [architecture patterns](../../../data-architect/references/architecture-patterns.md). | A consumer-specific decision record. Give the freshness target and fallback, choose medallion boundaries, processing cadence and read interfaces independently, and explain when a scheduled increment or authoritative source API meets the need. |
| [data-engineering](../../../data-engineering/SKILL.md) | Add `references/stateful-stream-processing.md`. Route it near the pipeline workflow. Connect it to existing CDC and recovery guidance where a request adds event-time behavior, mutable reader semantics or reader-visible diagnostics. | An implementation or incident response with explicit time and ordering semantics, correction policy, source and publication progress, independent reader verification, and recovery or reconciliation conditions. |
| Existing eval manifests and trigger probes | Extend [architecture evals](../../../data-architect/evals/evals.json) and [engineering evals](../../../data-engineering/evals/evals.json) with cases that exercise new observable behavior. Keep trigger probes separate. | Paired evidence of improvement on new tasks and preservation of adjacent behavior. |

Use the existing [replay plan](../../../data-engineering/templates/replay-plan.md), destination contract and quality guidance when a workflow asks for those artifacts. Include one compact worked example per reference and use the research fixtures as reviewer evidence. Installed references must carry the context required to be useful. Check every runtime reference resolves within its installed skill, and express cross-skill handoffs by skill name. Start with current frontmatter and catalog registrations. Consider a targeted description change only if the actual client misses the specialist requests. If a description changes, regenerate the affected catalog metadata and recheck the Magnus Mode fingerprint and route.

## Work breakdown and dependencies

| Step | Work | Depends on | Estimate | Completion evidence |
|---|---|---|---:|---|
| 1 | Capture the implementation baseline. Pin the current main revision and inventory the entry points, reference links, existing cases and intended client. Freeze the prompt roster, route expectations and output rubric. | Research qualification | 0.25 day | Baseline SHA, installed skill roster, probes and applicable CI rules recorded before scoring. |
| 2 | Author the architecture reference and add the focused routes. Use the hybrid dispute case and an ordinary scheduled report as contrasting workloads. | 1 | 0.5 day | A design can justify a choice from a consumer deadline and validate it through observed source-to-reader lag. Existing paths are present. |
| 3 | Author the engineering reference and add the focused routes. Walk late correction, a stalled dependency, append versus changelog, and commit-before-ack recovery. | 1 | 0.75 day | Worked outputs reconcile to the fixture's expected rows, and the pinned Delta evidence is described with its actual boundaries. |
| 4 | Review the handoff and packaging. Check that the architecture decision gives engineering the source of truth, freshness and failure contract, and that engineering returns reader and recovery evidence. | 2, 3 | 0.25 day | A reviewer can install either skill independently, follow its references and identify the handoff. |
| 5 | Update existing manifests and run discovery and output comparisons. Keep existing IDs. Include explicit names, symptom-only requests and adjacent controls. | 4 | 0.5 day | Separate discovery and paired output reports, plus a record of every required control that passed, failed or lacks evidence. |
| 6 | Validate candidate and rehearse rollback. Review documentation, inline contract boundaries, and recorded checks before requesting any integration action. | 5 | 0.5 day | Clean validation on the reviewed candidate, a recorded reversion rehearsal, and an explicit remaining-evidence list. |

Steps 2 and 3 can proceed independently after the shared contract is pinned. The dependency path through steps 1, 3, 4, 5 and 6 is roughly 2.25 working days if drafting overlaps. A single implementer doing both drafts sequentially needs roughly 2.75 working days, plus a proposed half-day buffer for rubric changes or CI fixes. Approval and CI queue time are separate from active effort. Keep the two skill changes reviewable by owner. Split delivery into two review units if actual patch size or feedback warrants it, using the joint handoff and paired controls in either case.

## Verification and rollback

| Verification | Method and decision rule |
|---|---|
| Existing discovery | In the same installed client and with the same competitor roster, compare baseline and candidate on ordinary warehouse design, scheduled ETL, CDC repair and one adjacent ML modeling task. Preserve the expected owner and reference family, including the adjacent task's route elsewhere. |
| Specialist discovery | Compare named Streamhouse, mixed freshness, late join correction and stale-reader prompts. Record whether the client selects the correct skill and opens the relevant reference. A comparison using preloaded reference text cannot establish discovery. |
| Task quality | Use the pinned baseline and candidate packages with the same model and settings. Compare the chosen path, cutoff, correct rows, failure policy and reader evidence. Hold the relevant change if a control loses an existing safeguard. Distinguish positive, contradictory and missing evidence. Keep advisory semantic review separate from execution and release evidence. |
| Reproduction | Run the worked Python case and review its expected results. Use the recorded delta-rs/DuckDB result for the scoped reader example. Repeat the pinned experiment only if changing that workflow or its claims. |
| Repository validation | Use the current CI commands for skill format and quality, eval schema and coverage ratchet, and Magnus Mode scope. Check relative links, installed references, generated catalog files if affected, and the exact reviewed revision. |

Rollback is scoped to the affected enrichment commit or commits. Before integration, rehearse on an isolated test copy by reverting the candidate commit and running the existing discovery controls and format checks. If a released enrichment misroutes adjacent requests or teaches an unsupported guarantee, the maintainer can open a revert with `git revert <enrichment-commit>` on a clean branch based on current main. Revert linked integration commits in reverse dependency order when necessary. Recheck the affected package and route, publish through the standard catalog process, and confirm the target client reloads the known-good package. Aim for less than half a day of active recovery effort, with review and client refresh timing recorded separately. A user-pinned installation needs its own refresh check.

## Risks and responses

| Risk | Likelihood / impact | Mitigation and response |
|---|---|---|
| Broad triggers cause normal warehouse or CDC tasks to load specialist material | Medium / High | Add reference-table routes first and test adjacent controls. Narrow ambiguous triggers or revert the trigger edit if a route regresses. |
| Duplication makes shared CDC and recovery behavior drift | Medium / Medium | Route back to existing methods and templates. Keep new content specific to stateful semantics and reader-visible evidence. Remove duplicate instructions introduced by the candidate. |
| A local table result gets read as a distributed connector or exactly-once business action guarantee | Medium / High | State tested versions and interfaces beside the example. Challenge the draft with a post-commit retry and a stale or unavailable dependency. Hold any claim outside the tested boundary pending evidence. |
| Model responses complete but leave routing or semantic quality unresolved | Medium / Medium | Record discovery separately and pin the paired setup. Retain controls and reviewer decisions. Treat missing evidence as pending and rerun only the failed scope on the current candidate. |
| Implementation scope expands into new named tool skills | Medium / Medium | Use the scored route and behavior results to evaluate the reference work. Return named tool skills to a separate evidence and maintenance decision. |
