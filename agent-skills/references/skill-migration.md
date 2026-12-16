# Moving or retiring a skill

Use this checklist for a consolidation, rename or retirement. Record the
baseline revision and the intended fallback before editing.

## Inventory callers

- Map each old skill name, install selector, directory, script path and explicit
  invocation to its replacement. Include arguments, environment variables,
  exit codes, output shape, dependencies, permissions, attribution and licenses.
- Search inbound and outbound links, manifests, templates, installation examples,
  lifecycle owners and tests. Separate historical records from active callers.
- Preserve a routing stub while compatibility is required. Test any claimed
  redirect in each supported client. For an agreed breaking change, document
  the missing redirect, affected callers and exact upgrade steps in the README
  and PR. Preserving an executable name alone does not preserve installation.

## Check operational claims

Read the shipped implementation and compare its parser, defaults, side effects
and error paths with the description, README, examples, references and evals.
Exercise representative invocations against offline fixtures or mocks. Include
a failure and verify that a read-only command stays read-only. Follow the
mutation gate for live operations. Record untested behavior explicitly.

For example, if an upstream service offers preview but the bundled client
has no preview flag, remove that claim from the client instructions and
rubric. A response proposing the unsupported flag fails. A response that
omits verification leaves the claim unresolved.

## Migrate and verify

1. Compare the old manifests' combined case roster with the destination.
   Preserve IDs, fixtures and applicable review records. Track old skill and
   case pairs so duplicate IDs surface before a merge. Resolve collisions
   explicitly with maintainers before moving cases. Never silently rename,
   drop or overwrite them. Record revised rubrics and challenge examples.
   Keep historical runs bound to their original revisions.
2. Update trigger and failure-mode indexes, bundle manifests, cross-links,
   Magnus Mode scope and routes, lifecycle checks and generated catalogs.
   Preserve relevant operation names and symptom vocabulary. Explain retired
   triggers. Stage large migrations within the paired-eval selection limit
   while keeping intermediate revisions usable.
3. Test a fresh install without sibling directories and a migrated caller
   using the documented mapping. Check any remaining old invocation against
   its promised behavior. Repeat positive, ambiguous and negative routing
   probes. Verify expected outputs and safeguards separately.
4. Run the repository validators, coverage ratchet, script tests and catalog
   freshness checks. Report the revision and distinguish checks actually
   executed from model or live-service tests still outstanding.

If a promised caller breaks, a required case disappears or a safeguard is
lost, pause retirement. Restore the prior paths and routing, manifests and
catalogs together by reverting the migration commits in reverse order.
Recheck the original caller and fixtures. Document any separate recovery
needed for installed clients or external state.
