# WebMCP — make website actions usable by agents

## Why Install This Skill

Give an agent a reliable way to look up a shelf, fill a form for review or
prepare a change while the person using your site stays in control.

Browser examples and the evolving draft use different APIs. This guide helps
you pick the right one, reproduce failures and check what a caller actually receives.

## What You Get

| Directory | Contents |
| --- | --- |
| references/ | Draft and Chrome guides, forms, safety, troubleshooting and research |
| templates/ | Working shelf finder with a manual form and a read-only tool |
| scripts/ | Local browser probe and result checks |
| evals/ | Scenarios for reviewing answers |

## Quick Start

From the skill directory, substitute your Chrome executable.

```sh
python3 scripts/probe.py --chrome /usr/bin/google-chrome
python3 scripts/probe.py --chrome /usr/bin/google-chrome --experimental
```

Look for both tools, shelf 9 and successful removal. A default build may
report `"chrome": false`. Each run uses a disposable profile in the current directory.

## Triggers

- Add a WebMCP tool or annotate an HTML form.
- Diagnose missing tools, stale calls or cross-origin discovery.
- Compare a browser implementation with the community draft.

## Requirements

Reading needs no setup. The probe needs Python 3.10+, writable space,
loopback access and headless Chrome. No model or account is needed.
