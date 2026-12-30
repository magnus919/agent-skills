---
name: webmcp
description: >-
  Implement and debug WebMCP (Web Model Context Protocol) page tools and callers.
  Use for document.modelContext, navigator.modelContext migration, window.toolManager,
  ToolSource, registerTool, toolname, toolautosubmit or iframe discovery.
  Do not use for MCP servers, MCP Apps or generic browser automation.
license: MIT
---

# WebMCP

First identify **who calls what**. A page publishes actions in a live document.
A script in an authorized document can be a caller. A browser agent has its
own visibility and selection rules. Success at one layer proves little about the next.

## When not to use

Use `frontend-engineering` for general component design and `playwright` for
ordinary browser tests. For unattended tasks after the tab closes, design a
service interface. A remote MCP endpoint alone cannot register page tools.

## Workflow

1. Record target build, platform, secure context, flags/trial, frame origins,
   user role, intended effect and fallback. Inspect capabilities before suggesting syntax.
   Read [evidence](references/evidence.md) for support, version or standards claims.
2. For every implementation and compatibility diagnosis read
   [generation guide](references/compatibility.md). Support the deployed
   generations by default, even for “latest Chrome”. Build one shared action
   with version-specific adapters and select one publisher per action at runtime.
   Use [read adapter](templates/compat.mjs) for same-document public reads.
   Test its API doubles with Node 20.3+ and Python 3.10+ via
   `python3 -B webmcp/scripts/test_compat.py` from the repository root.
   For draft conformance or migration read
   [draft](references/draft.md). For Chrome producers, consumers or frameworks
   read [JavaScript](references/javascript.md). For form discovery, validation,
   focus and submission read [forms](references/forms.md).
3. Specify the smallest useful action. Show one valid input, one rejection,
   result, visible UI transition and authority check. For any sensitive data,
   mutations, frames or agent integration apply [safety](references/safety.md).
   This work can change external state.
   Confirm the target, scope, and rollback path before acting. Read-only discovery may proceed without confirmation.
   Require explicit direction for destructive actions. Never exercise live writes as probes.
4. Use the Chrome-specific [fixture](templates/lab.html). For isolated reproduction,
   run [probe](scripts/probe.py) from a writable scratch directory with Python 3.10+
   and a trusted Chrome executable. See [diagnostics](references/diagnostics.md)
   for flags, exit codes, manual tests and rollout. Run
   `python3 -B webmcp/scripts/test_probe.py` from the repo root for verdict tests.
5. Return the requested implementation or diagnosis with reproduction steps,
   observed vs expected behavior, remaining untested layers and a reversible rollout.
   Report each target’s registration, discovery, invocation, removal, agent visibility
   and manual fallback separately. Finish when supported paths pass or document the first failing
   boundary, minimal reproducer and next discriminating test. Stop before external
   effects if authority, identity or outcome is unclear.
