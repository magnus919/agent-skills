# Transfer an existing stack safely

1. Capture the existing invocation and inventory, including stopped services, anonymous storage, external networks, bind sources and owner. Resolve project precedence from highest to lowest (-p, COMPOSE_PROJECT_NAME, last top-level name, project directory basename, current directory when no file was supplied). A new checkout path can silently select fresh storage.
2. Set the same project explicitly. For an independently managed existing volume, declare the exact name and external ownership, for example `volumes: {data: {external: true, name: shop_data}}`. Verify the resource exists on the selected daemon. Do not create a replacement to silence a missing-volume error. Migrate anonymous data separately while quiesced.
3. Capture an application-consistent backup and a recovery point. Restore to an isolated target and verify expected records and application reads. A live filesystem copy may be inconsistent. Rehearse on a clone without production credentials, outbound jobs or shared writable paths.
4. Freeze changes, disable competing automation and hold cleanup off. Compare proposed service names, file order, external resources and bindings against the inventory. A dry run is advisory. Stop on unexpected deletes, second projects, changed mounts, unresolved secrets or downtime beyond the agreed window.
5. Allow one owner to apply the same release. Confirm the expected data marker, worker count, endpoints and health. Observe one normal interval before scheduling updates. Keep the prior checkout and credentials recoverable under access controls.

## Exit and rollback

Gate reconciliation and delivery, drain jobs, inspect pending changes and confirm that detaching preserves resources. Keep the controller gated if deletion semantics are unclear. Restore the previous approved files and secret bindings. For direct control after authorization, using the recorded arguments, a two-file example is

```sh
docker --context "$ctx" compose -p "$project" -f compose.yaml -f compose.prod.yaml config --quiet
docker --context "$ctx" compose -p "$project" -f compose.yaml -f compose.prod.yaml up -d --wait
docker --context "$ctx" compose -p "$project" -f compose.yaml -f compose.prod.yaml ps --all
```

Under continued Git management propose a reviewed revert instead and observe the applied revision. Never run both paths concurrently. If a schema changed, establish old binary compatibility first. For incompatible data pause writes, preserve current state, choose a forward fix or an approved point-in-time restore with explicit lost-write accounting. Validate offline before switching traffic. Keep original data until recovery sign-off. A Git revert cannot undo writes.
