# Secure listeners, identities, and topic access

## Design the trust boundary

Start with an explicit listener and `allow_anonymous false` for a private
deployment. Permit only the required network paths. Give each device or service
its own identity and access only to the topics it publishes or consumes. Create
separate identities for management, monitoring, and bridges. `client_id` is
session identity and generally chosen by the client. Bind it to a verified
identity before relying on it as a security boundary. Keep `$SYS/#` and
`$CONTROL/#` under separate access policy.

| Authentication | Use it when | Details to verify |
| --- | --- | --- |
| Password file + ACL | A straightforward static installation | Run `mosquitto_passwd -c /path/to/new-passwords device-a` only for a new file. Omit `-c` to add or rotate a user. Use interactive entry. Check hash compatibility before rollback to older binaries. |
| Mutual TLS | Managed certificate issuance and revocation are available | Configure `cafile` or `capath` for client CA trust and `require_certificate true`. Use `use_identity_as_username true` to map the verified client's certificate CN to the ACL username. Use a constrained client CA with unique provisioned identities and test revoked or untrusted certs. Mapping identity changes how password authentication works on the listener. |
| Dynamic Security | Roles, group membership, and devices change while the broker runs | Use the plugin supplied for that exact build. Manage through `mosquitto_ctrl dynsec` over a trusted encrypted listener. Give the plugin writable protected state and test operations against a copy first. |
| TLS-PSK | A constrained client and broker both support it | Plan a unique key per identity, verified cipher compatibility, and key rotation. Use a dedicated listener if clients differ in transport or auth policy. |

### Static ACL and Mosquitto 2.1 plugins

The static template splits device, controller, and observer privileges. Topic
names are case-sensitive. `pattern` can use `%u` or `%c` only as a complete
level. Patterns are global across users covered by the ACL, including admin or
observer accounts. Use explicit `user` blocks when roles must be strictly
disjoint. Verify ACL behavior by sending actual messages and checking receiver
delivery as well as protocol acknowledgements.

For the single-listener static example on 2.1, remove the legacy
`password_file` and `acl_file` lines and adapt this layout. Load plugins
before the listener using the installed module names and paths.

```conf
plugin_load passwords /usr/lib/mosquitto_password_file.so
plugin_opt_password_file /mosquitto/config/passwords
plugin_load topics /usr/lib/mosquitto_acl_file.so
plugin_opt_acl_file /mosquitto/config/topic.acl

listener 8883
listener_allow_anonymous false
plugin_use passwords
plugin_use topics
```

Keep the TLS directives from the template on this listener. On 2.0,
`per_listener_settings true` switches legacy auth settings to listener scope.
Durable clients can inherit the ACL policy of the listener they most recently
used while disconnected. Validate reconnects on each listener before changing
multi-listener policy. In 2.1, prefer named plugin instances bound to each
listener and explicit per-listener anonymous policy.

### Dynamic Security startup and checks

An explicit portable bootstrap is
`mosquitto_ctrl dynsec init /path/to/dynamic-security.json admin-user`.
Guard the new file and its containing directory. Configure
`plugin_opt_config_file /path/to/dynamic-security.json` after the plugin
declaration. 2.1 also supports file-based initialization and other automatic
paths. Plan the bootstrap explicitly so generated plaintext password files and
broad demo accounts are avoided. Keep working administrator access while
changing defaults. Back up the plugin state separately from the broker DB.

For a 2.1 listener using Dynamic Security, declare and attach the plugin
like the named static plugins above. In 2.0, use `plugin` with the shipped
module path and check the scope implied by `per_listener_settings`. Do not
layer independent auth backends without establishing the order and how
their allow, deny and defer decisions interact.

For example, provision a service that can send events for device-a and
does not need subscriber access. Here `admin.opts` is a protected
`mosquitto_ctrl` options file for the admin endpoint and trust settings. Confirm
the authorization change before running the mutating commands.

```sh
mosquitto_ctrl -o /private/admin.opts dynsec createClient device-a
mosquitto_ctrl -o /private/admin.opts dynsec createRole device-a-publisher
mosquitto_ctrl -o /private/admin.opts dynsec addRoleACL device-a-publisher \
  publishClientSend 'devices/device-a/telemetry/#' allow 0
mosquitto_ctrl -o /private/admin.opts dynsec addClientRole device-a device-a-publisher 0
mosquitto_ctrl -o /private/admin.opts dynsec getClient device-a
mosquitto_ctrl -o /private/admin.opts dynsec getRole device-a-publisher
```

Check inherited group membership and default ACLs before assuming this role
is the entire effective policy. If the installed tool omits support for `-o`,
supply trust and endpoint settings explicitly and enter the admin password
interactively.

A client maps through roles and groups to event-specific ACLs. Test
`publishClientSend`, `publishClientReceive`, and the permitted subscriber
filters separately. An initial configuration can allow unmatched receive
events even when subscriptions default-deny. Inspect and set explicit defaults
when the requirement is tenant isolation. A literal subscription ACL matches
the filter string exactly. A pattern ACL compares it as a filter. Review
matching priority at role, group, and ACL levels. Stage updates with an admin
recovery path and verify recent sessions plus fresh connections.

## TLS and reverse proxies

- Supply the server leaf followed by intermediates in `certfile`, with its
  matching private key. Set the client trust roots and verify the SAN for the
  client-facing DNS name (or IP SAN for IP connections).
- On current 2.x releases, `tls_version tlsv1.2` sets the minimum. An ordinary
  TLS handshake proves encryption and server identity only. Use verified MQTT
  client credentials and an independent subscriber to test the application path.
- For browser clients use an explicit `protocol websockets` listener and a
  WSS-capable proxy or broker build. Check the client's WebSocket path, HTTP
  upgrade forwarding, the MQTT subprotocol, and proxy idle timeouts versus
  keepalive. Route raw MQTT through a TCP path. If a proxy terminates TLS,
  protect the backend connection and restrict any PROXY-enabled listener to
  trusted proxies. Never infer end-client identity from arbitrary headers.
- Check file readability and directory traversal under the broker UID.
  Certificate-manager symlinks can be refused by hardened builds. Stage
  protected regular files with a renewal hook, validate them, then reload and
  test using a new handshake. Keep the old pair for rollback.
- Check upstream and package advisories before rollout. Upstream 2.1.4 and
  2.0.23 contain fixes announced on 2026-11-17. Review affected builds, exposure,
  and vendor backports. Patch or restrict the affected feature while staging
  the update. Verify the running build and listener behavior afterward.

Verify known-user CONNECT, anonymous or invalid-user rejection, allowed QoS 1
delivery, and forbidden writes and reads using separate permitted test
identities. For mTLS, test missing cert and wrong CA. For credential revocation,
exercise an existing connection and a fresh CONNECT. Static password-file
reload alone does not disconnect authenticated clients.

- [Authentication methods](https://mosquitto.org/documentation/authentication-methods/)
- [TLS manual](https://mosquitto.org/man/mosquitto-tls-7.html)
- [Password utility](https://mosquitto.org/man/mosquitto_passwd-1.html)
- [Dynamic Security](https://mosquitto.org/documentation/dynamic-security/)
- [2.1 configuration example](https://github.com/eclipse-mosquitto/mosquitto/blob/v2.1.4/mosquitto.conf)
- [Upstream security advisories](https://github.com/eclipse-mosquitto/mosquitto/security/advisories)
