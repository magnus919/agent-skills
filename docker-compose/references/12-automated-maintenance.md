# Maintenance through review

Use the sample Dependabot configuration under templates/gitops/repo/.github only for the listed Compose directory. Add each new target deliberately. Confirm the updater actually discovers the image and opens a proposal against the watched branch. Review transitive compatibility, digest changes, supported architectures, migration notes and rollback windows. Keep privileged deployment jobs separate from PR checks.

1. Validate every affected model with placeholder credentials. Reject unplanned changes to mounts, user, capabilities, published ports or persistent resource identity.
2. Deploy the candidate to isolated staging. Test readiness, authenticated operations, a reversible write and recovery to the previous compatible image. Rehearse expand/contract schema changes with mixed versions.
3. Promote one target. Compare expected revision, image and request success against baseline. Stop on a failed request, missing data or excessive error rate. Resume batches only after the agreed observation period.
4. Preserve previous digests through the rollback window. Avoid concurrent host-side auto-updates. For direct Compose, after approval pull the reviewed image and use up -d --wait with the same files and project. Restart alone does not apply a new model.

## Credentials

Prefer scoped file secrets where supported. External references may resolve differently with no Git change. Stage overlapping credentials, check provider audit logs for the expected version, confirm the controller refresh mechanism and recreate consumers deliberately if needed. Test fresh sessions on every target. Do not infer rotation from an already-open connection. Restore the previous valid binding on failure. Revoke only after migration and authorization. Keep resolved config, environment dumps and credentials out of logs and Git.
