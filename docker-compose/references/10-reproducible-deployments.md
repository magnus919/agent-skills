# Reproduce a release

Record the immutable Git commit, Docker and Compose versions, exact file order, project, profiles, architecture, image digests, secret version IDs and external resource names. Use assets/deployment-record.md. A tag can move, an environment file can change and a database can advance independently.

From a trusted clean checkout, with the intended interpolation inputs and destination selected, run

```sh
docker --context "$ctx" compose -p "$project" -f compose.yaml -f compose.prod.yaml config --quiet
docker --context "$ctx" compose -p "$project" -f compose.yaml -f compose.prod.yaml config --images
docker --context "$ctx" compose -p "$project" -f compose.yaml -f compose.prod.yaml config --lock-image-digests > images.lock.yaml
```

Check support with config --help. Digest resolution contacts registries. Inspect the override privately, include it last in every validation and deployment and update it with the image proposal. Alternatively commit image references as repository@sha256 followed by a colon and the verified digest hex. Build once in trusted CI and publish before promotion. Do not assume a target-side build recreates the same bytes.

Promote the same artifact from staging with explicit target configuration. For multi-platform images distinguish the index digest from the selected platform manifest and local image ID. Verify platform support and compare the running image ID with the locally resolved image for the approved digest. Check deployment history for revision identity. A matching tag or successful config parse alone proves neither.

Before handoff, compare actual and proposed project, services and mounts with the read-only inventory. Review optional profiles separately. Do not infer content equality from equal volume names on different hosts.
