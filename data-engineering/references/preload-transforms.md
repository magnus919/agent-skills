# Transforming before landing

For a partner settlement file, do the following inside the approved processing boundary.

1. Capture source version and reader configuration. Enforce compressed and expanded size limits. Pin encoding, quote and escape rules, delimiter, header and trailer. Use a record-aware parser for multiline fields. If a broken quote makes subsequent boundaries unknowable, quarantine the partition.
2. Preserve account 0007 as text. Distinguish empty, absent, zero and explicit null. Parse money with decimal arithmetic and a currency scale table. Reject excess precision unless rounding is authorized. Require explicit timezone resolution for repeated local times. Retain conversion version and source locator.
3. Project an allowlist before logging, spilling or exporting. A new free-text column stays excluded. For positional records reject shifted layouts. Pin effective-dated lookup versions and require one matching tenant/account interval per payment. Route contested meaning to ontology-engineering and field repair to data-cleaning.
4. Give each source record one disposition. Count distinct rejected records even if several fields fail. Persist only permitted locators and reasons. Protect temporary disks, exception tables and diagnostic exports. Test by injecting a synthetic restricted marker into both successful and malformed rows and checking every output. Require producer reissue when raw replay is forbidden.
5. Generate candidate postings under a new version. Reconcile signed minor units per identity and currency against an independently decoded register. A corrected input gets a new version. Hold on missing required classes, unexplained exclusions or unresolved payments.

## Execution choices

Measure peak resident memory, spill, skew, scan time and restart cost with worst-case records. Use a streaming local parser for simple row projections. Batch with [Arrow](https://arrow.apache.org/docs/python/csv.html) for columnar conversion and declare types before inference freezes. Use DuckDB for local joins if spill fits the permitted volume. Its [reject tables](https://duckdb.org/docs/1.4/data/csv/reading_faulty_csv_files) can contain raw lines. Use Spark when partitioned compute justifies shuffle and operational overhead. Check hot keys and partition memory before scaling out. [Glue redaction](https://docs.aws.amazon.com/glue/latest/dg/detect-PII.html) needs independent false-negative tests. Reviewed 2026-12-24.
