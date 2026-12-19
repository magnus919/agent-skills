# Choose a delivery path

| Need | Smallest useful change | Acceptance test |
|---|---|---|
| Stable local hosting | Explicit Compose files, health checks, restart policy, backups | Reboot rehearsal and restore test |
| Reviewed history | Commit the model and apply a reviewed revision manually | Reconstruct the previous deployment |
| Automatic delivery | One trusted job applies a selected revision | Failed checks prevent rollout |
| GitOps | An agent pulls versioned desired state and continually compares or repairs observed state | Test a change without a commit and observe the selected policy |

A push job can deliver an update while leaving subsequent drift unnoticed. A webhook can wake a pull controller. Verify signature, replay protection and allowed ref, then fetch the authoritative revision. Polling trades detection delay for outbound-only access. Keep a periodic catch-up path for missed notifications. Measure time to healthy convergence independently of polling frequency.

## Repository layout

Copy the contents of templates/gitops/repo including the hidden .doco-cd.yml to a dedicated repository. Start with deployments/edge-a/compose.yaml. For an independent second host copy that directory to deployments/edge-b, change its release marker and add the second deployment document shown in the controller guide. Keep bootstrap credentials and state outside the watched tree.

Use one explicit mapping per target (repository, ref, subdirectory, ordered files, profile set, project, context). Prefer separate promotion commits for independent environments. A shared file edit may affect every consumer at once. Check the controller watches shared inputs before factoring them out.

Protect the deployed branch and review changes to mounts, builds, privileges, host ports, dependencies and secret references as host-level changes. Keep deployment credentials out of untrusted PR jobs. Give a controller read-only access to only the required repositories. Never let a second updater mutate the same project.

## Selecting an existing manager

- [Portainer](https://docs.portainer.io/user/docker/stacks/edit) exposes Git updates and manual redeploy for Git-backed stacks. Check Git attachment before editing.
- [Komodo](https://komo.do/docs/automate/webhooks) offers webhook-triggered actions. Identify the resource, action and authentication scope.
- [Dockhand](https://dockhand.pro/manual/) distinguishes Git stacks from external ones. Establish where remote checkouts live before relying on relative files.
- Doco-CD provides deployment configuration and selected Docker event responses. See the worked example.

Verify installed versions, edition, cleanup behavior and offline recovery. Git integration alone gives no guarantee that deletion, manual edits or secret changes are repaired.
