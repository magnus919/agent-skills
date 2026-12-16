# FlareSolverr — check readiness and manage browser sessions

## Why Install This Skill

Check a private FlareSolverr service and make authorized browser-backed requests from the terminal. The client returns JSON and needs no extra Python packages.

One installation covers one-off requests and longer workflows that reuse a session. Existing callers can keep either executable name.

## What You Get

| Path | Purpose |
|---|---|
| `scripts/flaresolverr` | Readiness, GET, POST and session commands |
| `scripts/flaresolverr-cli` | Identical standalone compatibility copy |
| `scripts/test-flaresolverr.sh`, `scripts/test_flaresolverr_cli.py` | Offline smoke and packaging checks |

## Quick Start

From the installed skill directory, run:

```sh
python3 scripts/flaresolverr health
```

Expect a JSON response listing sessions. Check its status before continuing. The default server is `http://localhost:8191`. Set `FLARESOLVERR_SERVER` or pass `--server URL` before the command to change it.

## Migrating from flaresolverr-cli

Install and invoke the **flaresolverr** skill. Update paths from `flaresolverr-cli/scripts/flaresolverr-cli` to `flaresolverr/scripts/flaresolverr-cli`. The arguments are unchanged. The old skill name has no automatic redirect.

## Triggers

- Check whether a FlareSolverr instance responds.
- Make an authorized browser-backed request when ordinary HTTP encounters a browser challenge.
- List or manage sessions for related requests.

## Requirements

Python 3.8+ and a running private [FlareSolverr](https://github.com/FlareSolverr/FlareSolverr) service. Use only for sites you have permission to access.
