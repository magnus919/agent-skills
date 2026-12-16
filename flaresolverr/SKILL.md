---
name: flaresolverr
description: >-
  Use FlareSolverr for readiness checks, authorized browser-backed GET or POST
  requests when Cloudflare or DDoS-GUARD presents a browser challenge, and
  session management on a private service, including flaresolverr-cli requests.
  Do not use for ordinary static retrieval, authentication
  bypass or access to restricted content without permission.
license: MIT
compatibility: Python 3.8+ standard library and a private FlareSolverr instance.
metadata:
  tags: flaresolverr, cloudflare, proxy, anti-bot, headless-browser, web-scraping
  sources: https://github.com/FlareSolverr/FlareSolverr, https://hub.docker.com/r/flaresolverr/flaresolverr
---

# FlareSolverr

Start with `python3 scripts/flaresolverr health` from the skill root. Both
[scripts/flaresolverr](scripts/flaresolverr) and the standalone compatibility
copy [scripts/flaresolverr-cli](scripts/flaresolverr-cli) provide the same commands.
Use this skill alone for both names.

## When not to use

Use ordinary HTTP for static pages. Stop if access requires guessing credentials,
bypassing authentication or exceeding the user's authorization. A browser
challenge does not establish permission.

## Mutation Gate

The health command is read-only discovery. GET and POST send traffic to an external target, and POST may change target state.

> Confirm the target, scope, and rollback path before acting. Read-only discovery may proceed without confirmation.

A POST or any request intended to change target state requires an explicit user directive. This skill does not authorize deletion, privilege changes, authentication bypass, or irreversible cleanup.

Session creation and destruction change service state. Require an explicit
directive for destruction and verify the exact ID. If ownership or staleness
is unclear, list sessions and stop. Destroying a session loses its browser state.

## Choose a command

Set global options before the command. `--server URL` overrides
`FLARESOLVERR_SERVER` (default `http://localhost:8191`). `--timeout SECONDS`
defaults to 60. Keep the service private.

| Task | Arguments after the executable |
|---|---|
| Check readiness or inventory | `health` or `session list` (both send `sessions.list` to `/v1`) |
| One request | `get URL` or `post URL --data FORM_BODY` |
| Reuse a session | `session create`, record the returned ID, then append `--session ID` to GET or POST |
| Authorized cleanup | `session destroy ID`, then verify with `session list` |

Use service-issued IDs. The client cannot choose names on creation, perform
a dry run or return only cookies. For a preview describe the plan without
executing it. Never omit the destroy ID, as the client sends an empty value.

## Verify and stop

Check the JSON status on stdout even on exit zero. For requests inspect the
returned HTTP status, final URL and response before reporting success.
Redact cookies, tokens and sensitive headers. Transport failures produce JSON
on stderr and exit nonzero. Check the configured address and service state
before retrying. Stop on unresolved challenges or uncertain POST outcomes
to avoid duplicate submissions.

## Setup

Run FlareSolverr separately, commonly with Docker:

```yaml
services:
  flaresolverr:
    image: ghcr.io/flaresolverr/flaresolverr:latest
    ports: ["127.0.0.1:8191:8191"]
    environment:
      LOG_LEVEL: info
```

Do not expose the service publicly. Prefer a pinned image tag in production and use the [vendor documentation](https://github.com/FlareSolverr/FlareSolverr) for browser and platform compatibility.
