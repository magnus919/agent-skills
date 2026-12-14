# Challenge a cleaning check

From the skill root run `python3 scripts/semantic-mutation-suite.py`. It prints a JSON array with one clean example and four independently damaged copies. It never opens production inputs. All amounts are synthetic signed cents in one currency. Negative values represent reversals. Dates and categories are required in this fixture.

1. Freeze the clean rows as an external ledger. Give the checker read-only access to that trusted ledger and each candidate’s rows in isolation. Verify the ledger remains unchanged. Keep the case name and violations with the evaluator. Compare by ID after checking key uniqueness and completeness.
2. Confirm that clean rows pass. The category case loses the only in-kind row. The date case loses all three dates. Both retain the 100-cent net. Removing the minus sign raises it to 180. Exchanging signs between B and C leaves even the sorted amounts unchanged.
3. Compare the reported mismatches with the expected ID and field pairs. Reject a checker that only reacts to the net change. Record partial localization separately from missed detection. Route surviving defects to qa-methodology.
4. For real imports derive approved category aliases, source date formats, currency scales and reversal conventions independently. Reconcile raw and transformed values per stable key, currency and time window. Check source coverage before interpreting a missing category. Keep ambiguous rows out of automatic repair and record reversible mappings.

Run `python3 scripts/test_semantic_mutations.py` to check the fixtures. Passing that test says nothing about your own pipeline.

Inspired by [Olickel’s examples at 15:10](https://ai.engineer/talks/Fa3hQVIKShw-just-in-time-ontologies-what-cheap-intelligence). The data here are invented.
