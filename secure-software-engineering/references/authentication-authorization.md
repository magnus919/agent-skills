# Authentication And Authorization

## Make The Decision Now

Separate identity proof from permission to act. Select an authentication protocol only after defining the relying parties, token holders, browser or service trust, phishing resistance needs, session lifetime, and recovery path. OAuth or OpenID Connect can fit delegated access; they are not universal answers for service-to-service or local trust models.

## Design For Enforcement

- Define a server-side authorization decision for every protected action and object: subject, action, resource, tenant, and contextual constraints.
- Derive identity and tenant context from validated credentials or trusted server-side bindings. Never grant authority from a client request field, prompt, retrieved document, or tool output.
- Enforce object-level checks on reads, writes, exports, and indirect references. Apply least privilege to people, services, jobs, and AI tools.
- Make session issuance, renewal, revocation, logout, recovery, and privilege changes explicit. Bind tokens to intended audience and purpose where the protocol supports it.
- Give automation narrowly scoped, short-lived credentials and independently authorize each material tool action.

## Evidence And Verification

Keep an authorization matrix and tests that exercise allowed and denied cases across roles, objects, tenants, direct endpoints, bulk endpoints, jobs, and tool calls. Inspect middleware and downstream services to prove a gateway check is not bypassed. Test expired, revoked, wrong-audience, and confused-deputy credentials.

## Misuse To Avoid

- Authentication-only APIs that expose any object named by an identifier.
- Frontend-only role checks, broad administrator tokens, or authorization performed only at routing.
- Letting an LLM decide whether a tool action is authorized; use it to propose intent, then enforce policy server-side.

Use OWASP ASVS stable 5.0.0 and the OWASP API Security Top 10 2023 edition as control-selection and risk-awareness guidance where adopted. See [source-index.md](source-index.md) for exact sources.

## PostgreSQL 19 authentication and backup evidence

Inventory database roles, client libraries and proxy paths before moving a
deployment from RADIUS or MD5. PostgreSQL 19 removes RADIUS. Test the approved
replacement across real client paths in rehearsal before retiring the old
path. For MD5-to-SCRAM changes, verify client support first, set SCRAM
password storage for rotated credentials, then change the applicable HBA
rules. Test successful, revoked, and incorrect credentials through the same
path. A server's MD5 warning is evidence for inventory and migration; confirm
the resulting authentication and rotation behavior directly.

Where server-side SNI is enabled, validate the certificate and hostname
through the actual client or proxy for each configured name. Include a
negative hostname or trust-chain test and recheck after certificate reload.
Record the principal, role and scope without retaining credentials or
private keys in verification logs.

In 19, `pg_read_all_data` includes large objects and is broad. Row-level
security still applies. Test the backup principal separately for ordinary
rows, protected rows and large objects. Use the right role for the declared
backup scope and restore into a separate target to prove that scope. A
role-limited dump that omits restricted rows can be valid for an export
with that scope. For full recovery, require evidence that every required
row and large object was included.

Sources [password authentication](https://www.postgresql.org/docs/19/auth-password.html),
[TLS and SNI](https://www.postgresql.org/docs/19/ssl-tcp.html), and
[predefined roles](https://www.postgresql.org/docs/19/predefined-roles.html).
