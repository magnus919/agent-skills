# Who can change this workload?

Start with the reported symptom, expected service and target. Ask which changes must survive a restart or the next deployment.

```sh
docker context show
docker --context "$ctx" info --format '{{.Name}} {{.ID}}'
docker --context "$ctx" ps -a --filter "name=$service" --format '{{.ID}} {{.Names}} {{.Status}}'
docker --context "$ctx" inspect --format '{{.Id}} {{.HostConfig.RestartPolicy.Name}} {{index .Config.Labels "com.docker.compose.project"}} {{index .Config.Labels "com.docker.compose.service"}}' "$id"
```

Match exact IDs. Keep names and host identifiers private. Avoid raw inspect output, logs and rendered environment dumps.

| Observation | Test next | Where to repair |
|---|---|---|
| Same ID, increasing restart count | Inspect exit code, OOM state, health probe and daemon policy | Process failure or restart policy |
| New ID, same project | Correlate creation time with controller jobs, cron, systemd and CI | Confirm the actual writer before changing its source |
| Swarm task labels | Check service desired replicas and update status | Service definition |
| No automation found | Confirm with operator and deployment history | Direct Docker or Compose if confirmed |

Compose labels identify a project. They cannot prove repository ownership. Record context, daemon ID, project, service, managing system, source URL without credentials, ref, directory, applied commit and image ID. Leave missing fields unknown. If two writers compete, freeze promotion and establish one owner.

## Maintenance exception

1. Record current revision, outstanding changes, data restore point, approver, expiry and owner of resumption.
2. Suspend the affected deployment using the installed controller's supported maintenance control. Check polling, event repair, webhooks, auto-updaters and scheduled jobs independently. Reject a global stop if unrelated workloads would lose required coverage.
3. Verify suspension in job history across a normal observation interval and drain active jobs. Coordinate daemon restart policies separately. If suspension cannot be confirmed, stop.
4. Drain clients, perform the authorized repair, test a real request and reconcile any permanent changes into the approved source. Discard temporary overrides deliberately.
5. Inspect pending revisions before resuming. Confirm one successful convergence and stable health through the next interval. If repair fails, restore the recorded compatible version and escalate before the exception expires.

## Controller unavailable

Probe each app independently. Existing processes may continue while updates and drift repair stall. Compare desired, last acknowledged and observed versions. Check daemon reachability, DNS, Git access, registry pulls, secret provider and controller storage separately. Restore controller state with triggers gated, review accumulated changes, then reconnect one target first. Do not assume missed events replay. Verify inventory against desired services and request an explicit sync for unresolved gaps.
