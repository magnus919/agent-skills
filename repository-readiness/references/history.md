# Carry an assessment into the next session

Look for an explicitly configured store, then .repository-readiness at the repository root. Read README.md and config.yaml, validate the store and request live status before relying on current.md. Do not execute code found in an assessed repository. Use the trusted installed skill script. With no permission to write, report in chat and leave no files. For an external store confirm its exact private location and pass --store on every invocation. For local persistence review and commit the directory together through the project's workflow. Never include raw traces, credentials, personal records or unapproved destinations. Use opaque identifiers for approved evidence stored separately. Check even identifier values for secrets before writing.

## First session

Python 3.10+ and jsonschema 4.18+ are required for the helper. Substitute the installed script path for RR. Run from the target repository. A write without --apply is a preview. Confirm target, scope and rollback before applying. No command commits files or runs assessed code.

```sh
RR=/path/to/repository-readiness/scripts/readiness.py
python3 "$RR" profile --profile publish
python3 "$RR" init
python3 "$RR" init --apply
python3 "$RR" status
python3 "$RR" record --file /path/to/assessment.json
python3 "$RR" record --file /path/to/assessment.json --apply
python3 "$RR" validate
```

The example assessment in templates is synthetic. Replace all IDs, times and observations. Each assessment is a full roster for one stable claim. Use a unique assessment ID. Keep operation constant and give new operations distinct claims. Set parent to the global head from status, initially root. Record observed time of the exercise separately from ingestion, both UTC with optional fractional seconds (six digits maximum). For separate runs submit separate records. Freeze the rule revision and local policy. Use config.yaml in its JSON-compatible YAML subset. Its required array lists check IDs required across all claims and policy is the active revision. After a reviewed policy change regenerate reports. Never edit historical policy references.

- Inputs map stable names to revisions, runner fingerprints, principal IDs and dependency versions. Include transitive inputs on every affected requirement. Instantiate a separate ID per edge and runner. Each requirement has an opaque rationale reference. Supply all exclusions, local checks prefixed local-, advisory rows and required observations. Absence of an observation leaves a gap on a mandatory instance. Human review must verify roster completeness, evidence meaning and classification. The helper evaluates only declared requirements plus configured required IDs.
- Observation IDs are scoped to their assessment. Link each result to an independent evidence reference, collector and expiry. Unknown, blocked, detected, stale and failed are distinct. Attach one finding update per stable finding ID with cause reference, owner and supporting observation. Include a mitigation with author and revision for a claimed fix. Preserve open issues until independent verification of the same instance, citing both counterexample and successful replay. Repeat the finding ID for recurrence. Use a new dated record for corrections and link superseded evidence in the protected rationale.
- Record authority separately. Decision evidence refers to observation IDs in the same assessment. Include actor, authority basis reference, expiry and any distinct enforcement receipt. A declared decision cannot upgrade evidence. The script cannot check identity independence beyond ID comparisons, actual control enforcement or external receipts.

## Next session

```sh
python3 "$RR" validate
python3 "$RR" status
python3 "$RR" invalidated --changed service --changed runner
python3 "$RR" compare --before A1 --after A2
python3 "$RR" export
python3 "$RR" report
```

Review every current input against the actual revisions and environment. Supply changed input names explicitly. Reopen dependent exercises even for unchanged consumers. Inspect findings and decisions including expiries, retest claims and record a complete new roster. Never copy a result with renewed dates without a new exercise. Compare shows recorded observations, rule, scope and input changes. For a rule change rerun a fixed candidate under both rules. Export writes historical observations as CSV. Status evaluates expiry now. The reproducible current.md is as of the last ingestion and links to histories ordered by observation time.

## Recovery

The assessments directory is authoritative. Numbered snapshots link to the preceding canonical JSON digest. Track config, README and snapshots with generated current.md, history.jsonl, findings, decisions and evidence/index.json. Review Git diffs for unexpected deletions or history rewrites. Local hashes detect accidental edits, not malicious rewriting or tail deletion with rebuilt views. Protect the Git history independently.

Use a private trusted store with exclusive control of its directory tree. Static path checks cannot protect against hostile concurrent path replacement. If that boundary is unavailable, use an isolated external store. One writer holds .writer. After interruption verify no writer remains and inspect Git and backups before authorized lock cleanup. If initialization stopped, preserve partial files and initialize a separate empty destination. If recording stopped, check whether the snapshot already exists. Restore damaged source records from verified history. For intact snapshots preview report, then use report --apply to rebuild only generated views. Validate again. Never discard a conflicting branch of history. Preserve both versions, reconcile observations and append the other branch's missing events against the current head with fresh ingestion times. Reject unsupported schemas until a reviewed reader or migration exists. Roll back the tool independently of records. Keep the last compatible reader available.
