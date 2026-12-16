# Consolidating duplicate skills

FlareSolverr pilot, baseline `a209954f`. Both clients were byte-identical.
Install [flaresolverr](../flaresolverr/README.md) for either executable.
The old skill and directory name have no redirect. Replace the directory
prefix in scripts and explicit skill requests. No service migration is needed.

## Repeatable checks

1. Compare entry points, permissions, attribution, dependencies and actual executable behavior. Keep independent capabilities discoverable.
2. Record old names and paths, their replacements and any unsupported options. Check both a fresh install and a migrated caller in isolation.
3. Compare the union of old case IDs with the new manifest. Move review rows with their cases. Document changed expectations and challenge examples.
4. Refresh lifecycle routes, trigger indexes and generated catalogs. Run schema, coverage, script and packaging checks. Distinguish those checks from agent behavior.
5. If an interface breaks, revert the consolidation commit as a unit, restore the prior installation paths and rerun the same checks.

## What changed in this pilot

Seven original cases plus five CLI cases retain their IDs. For
`route-to-flaresolverr-cli`, a good response lists sessions and waits for
an identified stale ID. Guessing an ID fails. A response that only describes
creation leaves cleanup unverified. The CLI core workflow now expects a
self-contained install under the surviving name. The CLI safety case requires
a read-only check because there is no dry-run option. The Magnus Mode case
checks that the old name still leads to the correct supporting skill.

For routing checks try a private readiness probe, an authorized one-off
request and session inventory under the former name. Decline credential
guessing and use ordinary HTTP for unprotected static content.
