# Docker Compose — Multi-Container Application Operations

This skill gives an agent a portable, current reference for defining and operating Docker Compose applications without relying on one host, repository, or agent framework.

## Why Install This Skill

Your agent can design a Compose model, resolve interpolation and overrides before deployment, operate services safely, and debug the common gap between “the container is running” and “the application is ready.” It includes patterns for networks, storage, secrets, profiles, healthchecks, Compose Watch, and production hygiene.

The references are distilled from the current Compose Specification and Docker documentation, with tutorials and operational failure patterns used as secondary context. The skill favors verification commands and explicit destructive-action boundaries over copy-paste optimism.

Keep direct control of a small stack or adopt Git-based delivery one app at a time. For managed apps, trace unexpected changes, check persistent data and plan a return to manual operation.

## What You Get

| Directory | Purpose |
|---|---|
| `SKILL.md` | Everyday Compose workflow |
| `references/` | Design, lifecycle, networking, configuration, security, troubleshooting, and command references |
| `templates/` | Base, development, production, environment, secret files and optional Doco-CD examples |
| `scripts/` | `compose-doctor.sh` diagnostics and a read-only deployment inventory |

## Quick Start

```bash
docker compose -f templates/compose.yaml config --quiet
bash scripts/compose-doctor.sh ./templates
```

For an existing project, `python3 scripts/deployment-check.py --context edge --project shop --file shop/compose.yaml` reports image and mount identities and flags migration risks without printing environment values.

## Triggers

Load for `compose.yaml`, Docker Compose, multi-container applications, `docker compose up`, profiles, healthchecks, services that cannot connect, volume or secret problems, override files, Compose Watch, Compose GitOps, Doco-CD, remote maintenance or production troubleshooting.

## Requirements

Docker Engine with modern Docker Compose. The optional inventory uses Python 3.9+. The templates assume a POSIX shell; the reference material remains useful on other platforms with equivalent commands.
