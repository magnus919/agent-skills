# Maintain, back up, and restore the broker

## Inspect current state

Capture the running binary and launch configuration, service UID, listeners,
persistence backend, effective paths, and image digest or package revision.
For built-in persistence, `persistence true` writes MQTT data such as retained
messages, queued messages and sessions to a broker DB. Record
`persistence_location` and `persistence_file`; the typical file name is
`mosquitto.db`. Check actual storage and ownership instead of assuming host
paths. With 2.1, check for a persistence plugin such as SQLite and follow that
backend's backup and restore rules, including any journal or WAL dependencies.

Built-in persistence writes on shutdown and by the configured autosave
policy. `autosave_interval` is time by default. With
`autosave_on_changes true`, it is used as a change threshold. A crash may
lose updates since the last save. A QoS acknowledgement establishes an MQTT
protocol step, not synchronous durable storage.

## Change or rotate

1. Use the `assets/change-record.md` to capture current state,
   acceptable loss, client disruption, an acceptance window, and rollback.
2. Stage candidates. Keep the previous files with their ownership/mode, and a
   compatible backup on independent storage. Run the target binary and
   client checks in isolation.
3. For reloadable changes, use the service's supported reload path or SIGHUP
   on POSIX if the process has a config file. Check each directive's
   reload behavior. Listener and plugin topology generally need a restart.
   Check logs and process state immediately after reload. Check real clients
   again because attached sessions and new handshakes may behave differently.
4. For restart, coordinate client reconnection and use graceful shutdown.
   Check session resumption, retained and queued traffic, bridge reconnection,
   data-directory writes, and listener policy after the change.

## Back up and restore

- For a clean built-in DB backup, gracefully stop during an authorized window,
  confirm the successful save and file path, and copy the DB. When stopping
  is unacceptable, request a POSIX SIGUSR1 save only with persistence enabled.
  Confirm completion in logs and take a storage-consistent snapshot of the
  completed DB and separately changing auth state. A forced save sets the
  checkpoint and does not coordinate external secrets or plugin data.
- Back up config/includes, configuration version, images or reproducible
  packages, TLS chain and trust roots, ACLs, credential hashes, and Dynamic
  Security JSON. Manage private keys and external credentials through the
  approved secret backup path. Encrypt backups and restrict access.
- Restore to an isolated broker using the matching version and backend.
  Restore permissions and writable directory ownership. Test authenticated
  reads and writes, retained replay, an established durable session and
  queued messages, and any Dynamic Security role or bridge required for
  service. Test a second restart and record observed recovery time and
  backup age.
- Before an upgrade, record DB format compatibility and preserve an immutable
  copy from the old version. A newer broker can rewrite the DB on save.
  Roll back using the old binary, old configuration, and its matching
  pre-upgrade state after confirming the loss window. Avoid two live brokers
  writing the same DB or sharing a bridge ID. Never delete the live DB as
  an initial recovery step.

- [Persistence options and reload annotations](https://mosquitto.org/man/mosquitto-conf-5.html)
- [Broker signals](https://mosquitto.org/man/mosquitto-8.html)
- [2.1 persistence plugins](https://github.com/eclipse-mosquitto/mosquitto/tree/v2.1.4/plugins)
