# Doco-CD operations

Use a controller only for requested automation. A webhook signals a change, polling checks the source periodically, and Docker event handling reacts to selected runtime changes. Test each independently.

## Bootstrap and updates

Keep a separately recoverable bootstrap Compose file, pinned controller image, durable /data backup and protected credentials outside managed application directories. Grant read-only repository access. Treat anyone who can change deployed Compose files as a privileged operator. Limit SSH contexts and secret access per trust boundary. Before upgrading, save the previous image and consistent controller state. Test a restored copy against an isolated daemon with disposable credentials. On incompatibility restore matching state and image together with triggers gated.

## Missing or unhealthy workload

For v0.142.0 the [event list](https://github.com/kimdre/doco-cd/blob/v0.142.0/internal/config/deploy/reconciliation.go) defaults to unhealthy. An explicit list replaces that selection. A long-running disposable service might use

```yaml
reconciliation:
  enabled: true
  events: [unhealthy, destroy]
  restart_limit: 3
  restart_window: 5m
```

Verify config acceptance, correct context, project ownership and [listener availability](https://github.com/kimdre/doco-cd/blob/v0.142.0/internal/reconciliation/reconciliation.go) at event time. Distinguish removal from stop. Review unhealthy restart suppression, scheduled jobs and one-shot completion before widening events. A bad health probe or unreachable dependency needs diagnosis before more restarts. Test recovery by comparing old and new IDs plus a client probe in an authorized disposable project.

## Rotate or retire

Stage a second credential, update the provider reference or version, verify refresh on the deployed controller version and request controlled redeployment if needed. Test fresh authenticated connections from every consumer with old sessions drained. Verify use of the new identity through provider audit records. Revoke the old credential only after explicit approval. On failure restore the previous valid binding and retest. Never print secret values.

Before retirement inspect [destroy settings](https://github.com/kimdre/doco-cd/blob/v0.142.0/internal/config/deploy/destroy.go) and [discovery cleanup](https://github.com/kimdre/doco-cd/blob/v0.142.0/internal/reconciliation/clean.go) separately. Explicit destroy defaults off but its volume and image removal flags default true. Disable removal explicitly where supported, verify effective settings, back up and test restoration before removing any definition. Verify retained volumes independently. Deletion requires explicit scope and authorization.

## Worked deployment (v0.142.0)

The two directories under templates/gitops have different trust boundaries. The bootstrap service has host-level Docker privileges. Never point it at an untrusted repository. Keep the local bootstrap independent so it can restore delivery after an outage.

1. Review repo/.doco-cd.yml, including its hidden filename. Publish only the contents of repo to an approved protected main branch. Replace the invalid URL in bootstrap/poll.yaml with its HTTPS clone URL. The example assumes public read access. For private Git, restrict credentials to the intended domain and mount them through a supported secret mechanism.
2. On an isolated daemon verify that project ledger-demo and loopback port 18080 are free. The app expects an external volume named ledger-demo-records. For a fresh authorized demo only, create it with `docker volume create ledger-demo-records`. For adoption stop if the existing volume is absent. Place a non-sensitive test marker there through the original writer before migration.
3. On the controller host, from bootstrap, validate with `docker compose config --quiet`. Verify the controller image provenance and pin a reviewed digest for production. After approval use `docker compose up -d`. Check controller logs privately for the expected repository, commit, directory and target. Inspect `docker compose -p ledger-demo ps --all` from the deployment directory. On the app host `curl -fsS http://127.0.0.1:18080/` should return blue. Verify /records still contains the marker.
4. Propose changing RELEASE to green. After merge check the applied revision and response, then revert the change through review. If Git advances without deployment check credentials, poll interval, watched branch, working directory and config parsing. If the revision applied but traffic is stale check context, image, health and request routing.
5. For a second daemon verify SSH identity and context from the controller account. Supply only its required Docker context metadata, SSH key and verified known_hosts to the controller at the paths used by the pinned image. Leave DOCKER_HOST unset. Confirm access from inside the controller environment before enabling delivery. Prepare the independent volume there. Append a separate YAML document to .doco-cd.yml after copying the app directory as described in the Git guide.

```yaml
---
name: ledger-demo
context: edge-b
working_dir: deployments/edge-b
compose_files: [compose.yaml]
remove_orphans: false
prune_images: false
destroy: {enabled: false, remove_volumes: false, remove_images: false}
reconciliation: {enabled: true, events: [unhealthy, destroy]}
```

Keep the second target gated until the first passes. Verify a different release marker on each host before wider promotion. The same volume name does not replicate data.

For a provider-backed test with an authorized 1Password integration, a deployment can declare `external_secrets: {DEMO_SECRET: "op://TestVault/Disposable/password"}`. Use a separate disposable consumer referencing that variable, restrict provider access and avoid exposing values through environment inspection. Change the provider value without a Git commit and observe refresh and fresh authentication before claiming automatic rotation. The sample web service has no credential dependency.

For removal follow the migration guide. Stop the isolated bootstrap service with `docker compose stop controller` from bootstrap only after checking all affected targets. Retain /data, app storage and the known-good files. Confirm the app remains reachable and manual control is established. Restart the controller only after ensuring its pending revision is safe.

## Recovery timing

Wait for the intended job to complete successfully and for container health to settle before testing removal. A new response can arrive while deployment is still in progress. The v0.142.0 listener suppresses events for a stack during deployment. If removal overlaps startup, check for a job waiting for services and resolve that deployment before diagnosing a missing listener.
