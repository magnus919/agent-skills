# openHop repeater research and integration plan

**Research question.** What can a MeshCore site operator install, operate and recover with the published openHop stack, and how can an agent verify each step against the operator’s exact hardware and build?

**Scope and method.** Review the host daemon, Core library, modem firmware and browser flasher as independent components. Inventory published stable releases and modem environments, then compare maintainer instructions with tagged source, manifests and regression tests. Treat development features, preview assets, and generic MeshCore firmware as separate evidence. Use the published openHop documentation as a navigation and operations source, and the running node’s readback as final authority for its setting values.

| Phase | Dependency | Deliverable and acceptance |
|---|---|---|
| 1. Commission and recover | Verify tags, release assets, exact board constraints, and host install paths | Repeater versus modem routing, board-aware flash/recovery, deployment and first-boot guide, version/source map, commissioning record, and cases for destructive flash and state recovery. Validate skill, links, manifest, catalog metadata and required PR checks. |
| 2. Operate and optimize | Phase 1 contracts for node, firmware, transport and identity | Runtime settings, regions and policies, RF Fabric, tuning and layered fault isolation. Add cases for two- versus three-radio behavior, CAD, policy precedence and telemetry. Validate on the current base and merge through its own PR. |

The critical path runs from verifying the released assets to commissioning, operating guidance, and exact-head CI. Allow time for a fresh main revision or a CI rerun. Use two independently useful cuts so installation can ship while the operational guidance is reviewed.

| Risk | Mitigation and rollback |
|---|---|
| Wrong board/update mode erases a deployed radio | Teach release and silicon matching, backup, and local recovery. Keep the known-good board image and its exact bootloader/update path. |
| Restore loses an identity, policy, or database | Inventory and test a consistent state backup. Restore the previous software **with** compatible persistent state in isolation, and prevent simultaneous use of a migrated identity. |
| Example config or UI is ahead of the installed version | Record source tag, dependency, image digest and modem artifact separately. Prefer source and readback when examples disagree. |
| A forwarding change looks healthy on the dashboard while RF or admin traffic breaks | Use known traffic and verify each direction and egress; retain host access and a known-good config. |
| Catalog regression | Revert the affected catalog PR on main. Phase 2 depends on Phase 1 links and should be reverted first if both are withdrawn. |

The evidence inventory lives in the [openHop source and releases reference](../meshcore/references/openhop-source-and-releases.md). Repository validation checks the documentation and eval contracts. RF, board flashing, power, and restore timing require owner-side bench tests.
