# Remote hosts and recovery

Use local Docker for one host. Separate Docker contexts select independent daemons. They offer no shared storage, rescheduling or automatic failover.

## Enrol a host

Verify the SSH key fingerprint through an independent trusted channel, including after a rebuild. Use a dedicated identity per trust boundary. Docker access can confer root-level control. Avoid unauthenticated TCP, forwarding broad credentials or disabling host verification.

After authorization, create a local selector and compare the returned identity to inventory.

```sh
docker context create edge-a --docker host=ssh://deploy@edge-a.example.org
docker --context edge-a info --format '{{.Name}} {{.ID}}'
docker --context edge-a compose ls
```

Use explicit contexts on every command. Remove a newly created local selector with `docker context rm edge-a` only if explicitly requested and unused. Verify bind sources, permissions, architecture, disk headroom, networks, registry access and backups on the daemon host. Local files may be absent there.

## Release ledger

Record one row per host with context, project, commit, immutable image, migration level, backup ID, health probe, timestamp and operator. Stage the smallest representative host. Drain traffic, deploy, test a read and a reversible write, then observe errors and latency for the agreed window. Stop on any failed probe, unexpected volume or regression beyond the agreed limit. Promote in bounded batches that preserve capacity. Check compatibility with older clients before changing a shared database. Delay irreversible schema removal until rollback closes.

## Replace or relinquish

Fence a lost host before enabling a replacement writer. Recreate network and storage prerequisites, restore an application-consistent backup to isolated storage, validate record counts and permissions, then start the recorded image against the recovered data. Test from the client network before switching traffic. If validation fails, keep traffic isolated. Return to the original host only if it still has authoritative data.

To leave a controller, pause all writers, preserve the effective file order, project, secrets and volume mapping, and compare manual Compose's proposed changes with current inventory. Disable destructive cleanup before detaching. If safe detachment is unavailable keep the controller gated. Verify manual lifecycle control and the same data before revoking controller credentials. To reverse, stop manual automation, restore the matching deployment definition and authorize one controller sync.

[Docker remote access](https://docs.docker.com/engine/security/protect-access/) · [Contexts](https://docs.docker.com/engine/manage-resources/contexts/)
