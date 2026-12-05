# Deploy and migrate Mosquitto

## Choose a deployment

| Environment | Procedure |
| --- | --- |
| Debian or Ubuntu | Install `mosquitto` and `mosquitto-clients` from the selected package source. Packages may start the service during installation. Check `systemctl cat mosquitto`, `systemctl status mosquitto`, and `journalctl -u mosquitto -b`. Confirm the actual configuration entry point, include directory, directories made writable by the unit, and UID. |
| macOS | Install with `brew install mosquitto`. Use `brew --prefix` for installation paths. Start in the foreground for a disposable lab and use `brew services info mosquitto` to inspect an existing managed instance. |
| Windows | Use the Eclipse installer and verify the service binary, startup arguments, account, and ACLs on config and data directories. Use a foreground launch for candidate testing, then use the service manager for changes. POSIX signal commands do not apply. |
| Docker Compose | From the skill root, use the `assets/compose.yaml` and provision the configuration directory alongside the copied Compose file. Choose a patched tag or adapt `image` to a verified digest. |
| Kubernetes | Keep the config and TLS secret mounted with version-specific file permissions. Mount writable persistent storage for state. Give each broker its own storage and use a single replica per stateful broker unless an explicitly validated architecture provides redundancy. Kubernetes Service routing does not share client sessions. |
| Source build | Prefer signed supported packages or verify Eclipse release signatures. Record CMake flags, linked TLS libraries, available plugins, and WebSocket support. Keep a reproducible build recipe and an update owner. |

From 2.0, starting without a configured listener (including the implicit
listener created by `-p`) uses local-only behavior. An explicit listener
defaults to rejecting anonymous clients unless configured otherwise. An explicit
`listener 1883` with no bind address can listen on all available interfaces.
Set the bind address and policy deliberately. Standard ports such as 1883 and
8883 are conventions. TLS is configured by listener settings.

For the Compose example, copy the static TLS config to
`config/mosquitto.conf`, install `config/topic.acl`, provision
`config/passwords`, and place the chain and key in `config/tls/`. Verify that
the actual broker UID can read them and write the named data volume. Some
entrypoints try to adjust ownership. Check the selected image and bind-mount
permissions if startup fails, particularly on rootless hosts or with read-only
mounts. Run `docker compose config --quiet`, then start and inspect
`docker compose logs broker`. The published host port binds to loopback.
Other containers on the Compose network use `broker:8883` and a certificate
valid for the hostname they actually connect to. Host port mapping alone does
not restrict peers on that network.

## Preflight in order

1. Confirm the version, service identity, mounted config path, includes, file
   modes, secret paths, and writable state directory. `include_dir` belongs
   in the main file and loads `.conf` files in case-sensitive alphabetical order.
   Review whether listener context crosses fragment boundaries. Use absolute
   runtime paths.
2. On 2.1 use `mosquitto -c /path/to/mosquitto.conf --test-config` and check the
   exit code. Still start a staged copy under the intended UID to exercise bind
   permissions, TLS material, plugins, storage, and actual traffic.
3. On 2.0 use a foreground instance with a copied configuration isolated from
   production. Change listener bindings to loopback and unused ports. Use
   disposable storage, omit live bridge connections and management plugins
   that contact production, and use the same release/build and service UID.
   `-p` does not remap the explicit listeners from your config.
4. Verify intended listen addresses, authenticated delivery, and expected denies.
   Cover IPv4/IPv6 and all transports in scope. Keep process liveness separate
   from broker readiness and end-to-end application checks.

## Release boundaries

| Transition | Reverify |
| --- | --- |
| 1.x to 2.0 | Local-only implicit listener. Explicit listener authentication. Earlier privilege drop means config, TLS, and auth files must be readable by the broker user. Recheck the negotiated TLS versions and persistence compatibility. |
| 2.0 to 2.1 | `--test-config` and pub/sub client `-o` available. The default inbound packet limit becomes 2,000,000 bytes. Static password/ACL and `per_listener_settings` directives are deprecated. Check plugin paths and listener scope. Invalid auth files can abort a reload. 2.1 also introduces built-in WebSockets. Rehearse your exact packaged transport and file modes. |

During a package upgrade, validate password hashes, cert chains, long packets,
bridge resumption, retained topics, and versioned backup restoration. Use
available security advisories to select a patched package and distinguish a
distribution backport from the upstream numeric version.

- [Upstream installation downloads](https://mosquitto.org/download/)
- [Migration to 2.0](https://mosquitto.org/documentation/migrating-to-2-0/)
- [Mosquitto 2.1.0 release notes](https://mosquitto.org/blog/2026/01/version-2-1-0-released/)
- [Configuration manual](https://mosquitto.org/man/mosquitto-conf-5.html)
- [Official image source and paths](https://github.com/eclipse-mosquitto/mosquitto/tree/v2.1.4/docker)
