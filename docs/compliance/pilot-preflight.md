# Pilot preflight · 2026-12-16

**Hold expansion pending #1057.** These checks cover local discovery only.
Repeat after merge against the published artifacts.

| Candidate | Router / SOC 2 / ISO assertions | Observed |
|---|---|---|
| `dacb10cb8249aa366a3a7f3ebc721dfb1de21311` | 32 / 18 / 17 | Discovery and rollback passed. Claude Code 2.1.128 accepted the marketplace manifest. |
| `81755d62a59eba0f71d0436bc4ff0743e4528e27` | 33 / 19 / 18 | Same discovery and rollback after adding ID checks. |
| `b4a998ede333ac7f68fa6283caece670f7925c15` | 34 / 19 / 18 | Same results after adding unsent brief check. Local links, catalogs, quality and 206 manifests passed. |

Copy each subset of the three packages into an empty CODEX_HOME/skills
under an isolated home. Initialize Codex 0.177.4 app-server over stdio and
request skills/list with forceReload enabled. For empty, each singleton,
each pair and all three, observed enabled pilot names matched exactly the
installed set. No discovery errors. For rollback, start with the five
[baseline](baseline.md) entry points at `851a3051`, add the three packages,
then move them outside the skill root. Observed five, eight, then the same
five entries. No live installation changed.

Run the [blind comparison](evidence-reuse.md) with authorized sources, a
permitted report, real buyer walkthrough and qualified independent reviewer.
The [public examples](procurement-comparison.md) cannot substitute for these.
Record actual routing, fallback, review time, acceptance and retests against
the [router](router-review.md), [SOC 2](soc2-review.md) and [ISO](iso27001-review.md)
rubrics. Verify published client behavior and routing rollback before freezing
the handoff. No behavioral verdict yet.

## Integrated rerun

Revision `8ca811802b83d00ed2d8a38dac0a38d4a944b6a0` includes the
conditional buyer case and adds all three skills as optional support for
Magnus Mode's risk step. Secure software engineering retains ownership.
The earlier missing catalog entries failed the checkout validation. After
correction all 11 Magnus Mode tests passed, as did the catalog checks,
changed-skill quality, 206 skill and manifest validations, coverage ratchet,
eight isolated discovery combinations and discovery rollback.

This revision contains 10 router cases with 37 assertions, six SOC 2 cases
with 19 and six ISO cases with 18. The three separate Magnus Mode routing
cases are outside that count. An attempted local generation smoke test was
stopped under resource pressure before any comparison. No model score,
routing behavior or independent qualification is inferred.

## Manual public comparison

The owner can run **Compliance pilot comparison** on main after reviewing
the exact input revision. Supply that full commit as reviewed_sha and the
verified offline digest as approved_digest. It requires a deliberate opt-in and the repository's
configured Nous endpoint and the free model pinned in the pilot workflow. No Jev grading or customer data.
There is one catalog check followed by at most 24 serial generations. No
automatic retries. A rejected request or incomplete response stops collection.

Run `python3 -I scripts/compliance_pilot.py` to print the plan digest offline.
The approved digest covers the model, system instructions and entire set of
case, arm and message triples before randomization. If it differs from the
approved value, inspect the changed inputs and obtain renewed authorization
for any change in scope before updating the pin.

Each of B1, P01, P02 and P03 uses six contexts. The baseline is the
security-audit-methodology entry point, unchanged from the original baseline.
The reference adds only the buyer decision table. The router receives its
entry point, table and routing instructions with no specialist (0), SOC 2 (1),
ISO 27001 (2) or both (3). Available specialists contribute their entry point
and workflow. Exclude worked examples, rubrics and reviewer keys. This tests
supplied context, not runtime tool selection or dispatch.

Give the reviewer only the randomized pilot-responses files and the case
inputs. The model can reveal its context through wording. Record any inferred
origin before scoring. Keep the separate pilot-comparison-key artifact away
from reviewers until verdicts are frozen. Both artifacts are accessible to
repository readers for 14 days, so blinding relies on reviewer protocol.
Verify all response hashes and the full case roster before comparing results.
Record missed evidence, unsupported claims, review minutes and buyer acceptance
separately. A successful workflow means collection completed only.

## Evidence-gap follow-up

At skill revision `2d08c7827eadcc43e808f797f2d61abdc3f0394c` the same
eight discovery configurations, rollback, Magnus Mode checks, catalog checks,
206 skill validations and 206 manifest checks passed locally. The router has
10 cases and 37 assertions, SOC 2 has seven and 22, and ISO 27001 has six
and 19. The added emergency approval case separates missing evidence from
a confirmed policy exception. The ISO return now records post-treatment
risk and the comparison with acceptance criteria.

The corresponding public comparison digest is
`b0eb6132e10ad52281a7e4fe4f5ddee602ba6408352dc896766bcca481cc6e63`.
The comparison still uses four public inputs across six contexts. Recompute
the digest on the reviewed main revision before dispatch. Seven offline
workflow tests passed with mocked requests. No live result is implied.

## Category clarification

The [AICPA guide excerpt](https://assets.ctfassets.net/rb9cdnjh59cm/2paxzm46AxmwDDSZGkdtFS/c01813c67d26de154898653c121a92ea/AAGSOP22E.pdf#page=29)
uses an availability-only examination to illustrate coverage of all common
criteria. The workflow now distinguishes these from the named categories.
The availability-only case brings SOC 2 to eight cases and 24 assertions.
Only the public workflow wording changed in the model inputs. The revised
digest supersedes the earlier pin for the same 24 requests.

`1e39dd3da163d15bd5d711f151c6c46cc48d768bcef3fee3462d95625d0ea9f0`

## First dispatch and revised model pin

At `ef507ad1b70f57b5df7cf402bfbc5a94605182ad` all eight local discovery
configurations and rollback passed again (24 cases, 80 assertions).
[Run 49878086512](https://github.com/magnus919/agent-skills/actions/runs/49878086512)
stopped at the authenticated catalog lookup with HTTP 403. Zero prompts
were submitted. No comparisons or behavioral conclusions are available.

On 2026-12-16 an unauthenticated GET to the
[Nous catalog](https://inference-api.nousresearch.com/v1/models) returned
403 without a User-Agent and 200 with the pilot identifier. The public list
omitted `poolside/laguna-s-2.1:free` and showed zero input and output prices
for `upstage/solar-mini-4-5:free`. The pilot now pins the latter independently
of the general eval setting. Hold if the authenticated list omits it.
The provider, four inputs, six contexts and generation cap are unchanged.
The new digest supersedes previous model pins.

`90ffb7438bb88620c8fa5b000996d019676146e4337f1efbedfac2e53e54e32b`

## Generation attempt and decision

**Hold #1057.** [Run 49880856126](https://github.com/magnus919/agent-skills/actions/runs/49880856126)
on 2026-12-16 at `4cf51594457fdb9b0f3a9aa744638d6d75d36a8d` passed the
authenticated catalog lookup for Solar Mini with the revised digest above.
The first generation returned HTTP 400. Collection stopped without retry.
GitHub listed zero artifacts. The randomized case and context were never
written to a mapping, so the rejected request cannot be assigned to an arm.

| Evidence | Result |
|---|---|
| Planned / attempted / usable generations | 24 / 1 / 0 |
| Complete six-way comparisons | 0 of 4 |
| Scope, period, evidence pointers and assurance distinctions | Unassessed |
| Relative benefit over the baseline or focused reference | Unknown |
| Independent review, review time and buyer acceptance | Unavailable |

The status alone cannot establish why the request failed. Future HTTP errors
report the request stage and a fixed hint derived from at most 8 KiB of
the error body. A keyword match is diagnostic only. Never include raw provider
responses in an issue. Reconfirm the external request budget before a new
comparison. Keep all cases and arms together on one reviewed revision.

The catalog maintainer can reproduce discovery and rollback above. The
account owner still needs to supply a permitted walkthrough and confirm
demand. Qualified reviewers need authorized materials and a permitted
report to check the mappings and exceptions. Leave the handoff unfrozen
until those checks and any necessary retests are complete.

## Claude Code installation and removal

On 2026-12-16 Claude Code 2.1.128 listed all three pilot entries as
available from revision `af3c3deae42ca2091c37f026f8853544cff08b0c`.
Two independent local runs passed the following sequence. Each step
changed one plugin. The enabled IDs matched the expected set at every step,
and every file belonging to each selected package matched its source bytes.

| Action | Enabled plugins after the action |
|---|---|
| Add local marketplace | None |
| Install compliance | compliance |
| Install compliance-soc2 | compliance, compliance-soc2 |
| Uninstall compliance | compliance-soc2 |
| Install compliance-iso27001 | compliance-soc2, compliance-iso27001 |
| Install compliance | All three |
| Uninstall compliance-soc2 | compliance, compliance-iso27001 |
| Uninstall compliance | compliance-iso27001 |
| Uninstall compliance-iso27001 | None |

To repeat, export only the tracked marketplace manifest and the three
package directories at that revision into a local source directory.
Use a separate temporary HOME and CLAUDE_CONFIG_DIR with nonessential
traffic and auto-updates disabled. Run `claude plugin marketplace add`
with the absolute source directory, then `claude plugin list --available --json`.
Use `claude plugin install` or `claude plugin uninstall` with each name
suffixed by `@magnus-agent-skills`. Inspect enabled IDs and installPath
with `claude plugin list --json` after every action. Remove the isolated
configuration and local source when done.

**Cache boundary.** The marketplace uses a shared source root and a
per-entry skills selector. In the second run each single-plugin cache
contained all three SKILL.md files even though only one ID was enabled.
Use the enabled list for plugin inventory. Do not infer that unselected
files are absent from disk. Version displayed as unknown for the local
router installation, so retain the source commit for reproducibility.
This test does not establish runtime dispatch, published marketplace
behavior, assessment quality or acceptance by a reviewer.
