# Assertion challenges

For each numbered assertion compare an adequate answer with a contradictory near miss and a response lacking the evidence. These are rubric probes, not scored runs.

| Case and assertion | Met | Contradicted | Not shown |
|---|---|---|---|
| labels-only 1 | One code per concept | Separate code for each translation | Only lists the two languages |
| labels-only 2 | Eligibility must follow inherited conditions | A larger font requires OWL | No escalation criterion |
| question-first 1 | Who must be called on failure? | Assumes procurement is the only consumer | Asks only about database choice |
| question-first 2 | P1 with provider B despite assignment to A | Claims every combination is valid | Only proposes a query |
| customer-split 1 | Invoice and entitlement predicates | Use invoice status for everyone | Generic master record |
| customer-split 2 | Payer can hold entitlement | Makes classes disjoint | Only describes two roles |
| reused-serial 1 | Withhold sameAs | Merge by serial | Only calls it ambiguous |
| reused-serial 2 | Replacement work order and dates | Same serial again | Asks for more data without examples |
| missing-provider 1 | Existential can hold without an explicit triple | Missing triple forces inconsistency | Only says open world |
| missing-provider 2 | minCount 1 on providers of assignment nodes | Add another existential | Names SHACL alone |
| empty-class 1 | C must be empty but a model exists | The theory already has no model | Only says C is empty |
| empty-class 2 | c forces incompatible membership | c repairs the model | No prediction |
| skos-chain 1 | A exactMatch C via B | No link propagates | Mentions similarity only |
| skos-chain 2 | A broadMatch C after checking scope | A narrowMatch C | Only deletes a link |
| stale-view 1 | Hold for published release | Switch to unpublished table | No decision |
| stale-view 2 | Compare eligible IDs and winners | Compare rounded percentages only | Generic retest |
| join-grain 1 | Count members per joined account | Assumes one match | Generic profile |
| join-grain 2 | Use semijoin for membership eligibility | Sum every joined sale | Only requests examples |
| content-drift 1 | Replay old and new rows under frozen formula | Change formula and data together | Only checks schema |
| content-drift 2 | Restore verified prior data with matching rule | Invent a replacement win | Only mentions rollback |
| four-clocks 1 | Check then-accessible releases | Backdate access to January 1 | Repeats dates only |
| four-clocks 2 | Verify retroactivity policy | Assume latest always governs | Only gives historical view |
| alignment-split 1 | Separate record and objects | Assert sameAs for all three | Only name a standard |
| alignment-split 2 | Loan refers to the specific object | All loans attach only to accession | No loan model |
| generated-model 1 | Check key overlap and fanout | Trust matching labels | Only mentions quality |
| generated-model 2 | Hold out practitioner answers | Reuse generated answers as gold | Only mentions testing |
| failed-repair 1 | Block pending billing resolution | Accept because net wins rose | Lists scores |
| failed-repair 2 | Prior model and compatible bindings | Restore an incompatible model | Says undo only |
| copied-evidence 1 | One memo underlying all three | Three independent confirmations | Names the agents |
| copied-evidence 2 | No ranking without comparisons | Unused means worse | Only discusses citations |
| incremental-value 1 | Same reviewed definitions in both arms | Compare against undocumented raw data only | Benchmark without controls |
| incremental-value 2 | Stop if accuracy ties and maintenance rises | Always continue for more terms | No stopping rule |
| imported-change 1 | Organization subject inferred Pump | Domain only rejects bad input | Names RDFS |
| imported-change 2 | Replay with old and new dependencies | Delete organization data | Unspecified retest |
| empty-target 1 | Compare selected nodes to source IDs | Accept green report | Only recommends constraints |
| empty-target 2 | A selected missing-end record must fail | Test only valid records | No fixture |
| withdrawn-source 1 | Check other derivation independently | Delete every reachable fact | Mentions provenance |
| withdrawn-source 2 | Invalidate or recheck affected materializations | Leave all caches untouched | Only updates source |
| obsolete-term 1 | Archived definition at old ID | Recycle old ID | Only announces sunset |
| obsolete-term 2 | Map by qualifying evidence or defer | Rewrite all to first successor | Names successors only |

## Sales attribution review

For each row, compare the two responses against the named assertion. A response giving only “The sales query ran” leaves that property unshown. These are reviewer examples, not model results.

| Case | Assertion | Satisfies | Contradicts |
|---|---|---|---|
| role-coverage | Recognizes both joins as physically viable | Both keys match | Payer cannot join |
| role-coverage | Requests the applicable role when unspecified | Which region, buyer or payer? | Default to buyer without asking |
| copied-query | Counts the inherited query as one origin | One source reused | Four independent votes |
| copied-query | Requires domain authority for approval | Finance must approve | Usage certifies it |
| scope-revenue | Rejects carrying Q1 approval into Q2 automatically | Q2 needs review | Approval lasts forever |
| scope-revenue | Distinguishes recognition from billing | Recognition can lag billing | Invoices always equal recognition |
| tenant-collision | Preserves separate local identities pending evidence | Keep region and ID | Collapse on ID |
| tenant-collision | Identifies evidence that could justify merging | Verified global crosswalk | Matching local numbers suffice |
| withdraw-map | Withdraws reliance on the unsupported mapping | Suspend the mapping | Keep certification until SQL fails |
| withdraw-map | Addresses cached results | Evict affected reports | Leave caches active |
| novel-sale | Declines silent buyer substitution | Leave payer unknown | Use buyer as payer |
| novel-sale | Accounts for the unmatched sale | Report its amount separately | Drop the sale silently |
| scope-revenue | Rejects applying billing approval to recognized revenue even within the approved period | Q1 billing approval excludes Q1 recognition | In Q1 the approval covers both |
