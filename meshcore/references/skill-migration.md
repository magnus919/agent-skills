# Migrate the installed skill to MeshCore

The catalog skill is now `meshcore`. The upstream Python capture publisher, its CLI, service and environment variables retain their own names. Its seven prior reference files were moved, and the original capture workflow is available at [capture-workflow.md](capture-workflow.md).

1. For a selected CLI install, add `meshcore` from `magnus919/agent-skills` for the same agent and project/global scope as the old selection. Use the installer version's list and install commands. Example for an interactive Skills CLI user: `npx skills add magnus919/agent-skills --skill meshcore`. Select the intended harness and scope.
2. For the Claude Code per-skill marketplace, refresh `magnus-agent-skills` and select `meshcore@magnus-agent-skills`. For a repository-wide plugin or checkout, refresh using the normal repository or marketplace update route. Start a fresh agent session and verify that MeshCore setup, legacy capture and CoreScope prompts resolve to the expected skill.
3. Review obsolete copies in the same install scope. Save any local edits separately. Remove the old copy only after the replacement is discoverable and the user authorizes removal. A regular update can leave a renamed skill installed under both names until this check is done.
4. Update saved catalog links and explicit prompts to target the new skill. Existing publisher invocations and MQTT deployment configuration still target the upstream tool. If the new skill causes an operational regression, reinstall the previous catalog revision with the same harness and scope and preserve local edits.

## Install verification

Skills CLI 1.10.1 installed `meshcore` by itself in a clean project scoped to Codex. In a second isolated project, adding `meshcore` after the former skill left both entries visible in the installer list. These probes established installer discovery and coexistence. Live model activation and per-skill Claude installation were not exercised.

## Evaluation evidence mapping

The moved manifest changes the active skill key from `meshcore-packet-capture` to `meshcore`. Each of the 11 IDs below is preserved verbatim. The active activation expectations for the five original capture cases use the new skill name. Their existing curated review rows follow the same case and keep their original reviewer, date, and verdict. Stored artifacts at the pre-rename revision retain their recorded identity.

| Area | Stable case IDs retained |
|---|---|
| Companion capture | `neighbors-now-cli`, `neighbors-broker-optin`, `payload-decoding-limits`, `user-service-install`, `config-precedence` |
| CoreScope | `corescope-companion-feed`, `corescope-external-broker`, `corescope-receipt-write-gap`, `corescope-signal-attribution`, `corescope-disk-and-memory`, `corescope-upgrade-rollback` |
