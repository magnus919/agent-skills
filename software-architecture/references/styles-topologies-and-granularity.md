# Styles, Topologies, And Granularity

Choose a shape because it fits the scenarios and ownership, not because the label is fashionable.

## Style comparison

Compare a modular monolith, separately deployed services, event-oriented collaboration, batch or workflow-oriented integration, and managed platform capabilities by the same questions: where policy lives, where data is authoritative, how callers coordinate, how failures surface, how teams deploy and operate, and how the shape changes later.

## Worked example: choose what to share across app platforms

A small team ships the same account and inbox workflows on web, macOS and iOS.
The backend API stays authoritative. All clients need accessible sign-in, and
iOS users need system file picking for attachments. The team also wants fast
launch and small downloads. Compare the designs against those same requirements.

| Design | Shared and host-specific responsibilities | Costs to evaluate |
|---|---|---|
| Separate platform UIs | Share API contracts and portable domain rules where the toolchains allow. Each UI owns view state, input, rendering and OS integrations. | Direct access to platform controls and accessibility APIs. More UI implementation and contract testing across teams and releases. |
| Shared web runtime | Share UI, state and browser rendering. A native shell owns file picking, lifecycle and other OS integrations through an explicit bridge. | One UI runtime to maintain. Measure the browser/runtime footprint in each package and qualify keyboard, assistive technology and lifecycle behavior in the packaged shell. |
| Shared declarative UI with host renderers | Share the view model, UI actions and portable domain logic. Host renderers own widget mapping, focus, accessibility and OS integrations. | Maintain or adopt a compiler, runtime and host adapters. Evaluate which platform APIs and accessibility behaviors the framework exposes. Measure startup and package size on actual targets. |

For this team, prototype the shared declarative option with one sign-in and
attachment journey before committing. Require VoiceOver on a physical iPhone
to complete sign-in and invoke the system picker, then verify that cancellation
returns focus to the attachment control. Verify keyboard sign-in on the web
build. Compare launch to usable interaction and download size with equivalent
features, packaging and device conditions. If the prototype leaves a required
capability unverified, keep the design decision provisional and assess the
alternative that gives the team a feasible path to that capability.

Exact illustrates the declarative model with host-specific rendering. Rakazo
illustrates keeping an existing API and reusing selected domain logic in a new
client. These examples describe design structure. Qualify performance and
platform capabilities against the intended product.
See the [Exact architecture](https://github.com/expo/exact/blob/4ee1c3d05c1d54ff4b986c7ad23af23e4caa2005/README.md#how-it-works)
and [Rakazo shared code](https://github.com/elie222/rakazo/blob/fa7e069e6321e8c9a4ec027d7cffe1c0f130a401/apps/exact/README.md#shared-code).

## Deployment topology

Describe runtime placement and trust boundaries separately from logical boundaries. Include process and network hops, regions or zones, data stores, queues, ingress and egress, and operator paths. Show which parts are managed by the application team and which are substrate responsibilities. Route concrete cloud resource selection or provisioning to `platform-engineering`.

## Granularity test

A boundary is promising when it has a coherent policy, an owner who can change and operate it, a stable interaction surface, data authority that can be stated, and a failure behavior that callers can tolerate. A boundary is premature when it exists only to reduce file size, mirrors team names without ownership, requires frequent distributed transactions, or adds a hop without a scenario that benefits.

## Cloud topology questions

For a cloud design, document regional assumptions, availability zones, state placement, network admission, identity boundaries, dependency failure, deployment blast radius, data movement, and recovery. Do not claim provider resilience from a service name alone. Load `platform-engineering` for substrate implementation and `capacity-and-cost-engineering` for measured capacity or spend.

## Diagram handoff

Use `c4-diagramming` for context, container, component, or code views. A diagram supports the decision; it does not replace ownership, runtime behavior, or evidence.
