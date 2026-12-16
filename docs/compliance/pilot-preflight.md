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
