
## Sales attribution review

For each row, compare the two responses against the named assertion. A response giving only “The sales query ran” leaves that property unshown. These are reviewer examples, not model results.

| Case | Assertion | Satisfies | Contradicts |
|---|---|---|---|
| tenant-fit | Tests tenant plus ID | Match tenant and payer ID to tenant and customer ID | ID alone suffices |
| tenant-fit | Measures multiple matches per sale | Count matches by sale | Only check distinct coverage |
| sample-logs | Protects sensitive query literals | Strip emails locally | Upload raw SQL |
| sample-logs | Recognizes common lineage | One dashboard origin | Each copy independently confirms |
| payer-view | Compares regional allocations | Compare East and West separately | Grand total suffices |
| payer-view | Identifies dependent outputs for revalidation | Recheck invoice reports | No report needs review |
| line-grain | Avoids repeating invoice value per item | Use EXISTS for eligibility | Sum invoice after line expansion |
| line-grain | Verifies contributing invoice identities against an independent register | Compare eligible IDs to a separately maintained invoice register | Compare two ID sets from the same query |
