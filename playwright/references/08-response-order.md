# Turn a stale-result discovery into a regression

**Wait for the application decision for the delayed request.** Use a
request-specific signal emitted after the UI applies or discards that reply.
For example, assert `await expect(result).toHaveAttribute('data-handled', 'A')`
before reading the displayed result. If no decision signal is observable,
add a test hook or report that the ordering remains unverified.

Preserve the original trace and fixture before reducing. Register routes
before navigation and the first request observer before clicking. Hold A,
wait for its request, trigger B, wait for B to render, release A and wait
for the application to finish handling A. Check the active label and value
at that checkpoint. Waiting only for the response can pass before the
handler runs. For a fetch UI, the [response event](https://playwright.dev/docs/api/class-page#page-event-response) reports arrival of
status and headers. Reading the body, rendering and ignoring stale data
can all happen later. Observe the application handling the specific
request ID (the example sets `data-handled` after the decision). A
request-body assertion cannot establish handler order. A replay that serializes A and B has lost the race.

Copy [the isolated example](../templates/reversed-search.spec.ts) into
the test directory of a trusted Playwright Test project with Chromium.
Run from the project root with the installed runner. These commands assume
a project named `chromium`. Substitute the actual Chromium project name
from the config. For a standalone Chromium-only suite without named
projects, omit the project flag. Use fresh output directories for each
investigation because the runner clears its output directory on startup.

```sh
STALE_FIXTURE=1 npx --no-install playwright test reversed-search.spec.ts --project=chromium --workers=1 --retries=0 --trace=retain-on-failure --output=results-stale
STALE_FIXTURE=0 npx --no-install playwright test reversed-search.spec.ts --project=chromium --workers=1 --retries=0 --output=results-fixed
```

The first run must fail on apple under B instead of banana. A timeout or
missing browser is an invalid control. The second must keep banana.
Keep original, reduced and repaired runs separate. The synthetic checkpoint
tests rendering logic only. It cannot prove backend persistence or exclude
a shorter flash between checkpoints. For a transient witness preserve
frame evidence and exercise the opposite completion direction separately.
When adapting to repeated identical queries, use a unique request generation
instead of matching on the query string alone.
