# Authority, frames and consequential actions

Review against [draft section 6](https://webmachinelearning.github.io/webmcp/) and
the [privacy questionnaire](https://github.com/webmachinelearning/webmcp/blob/main/security-privacy-questionnaire.md).
The controls below are application recommendations. Browser hints do not enforce them.

## Trace the boundary

Draw person → agent → caller document → owning document → service → recipient.
For each edge write the origin, identity, data passed, claimed authority,
visible effect and cancellation point. Include third-party scripts running in
the owner origin. Same-origin code shares substantial authority. Isolate
untrusted content before exposing account operations.

| Surface | Failure | Control and evidence |
| --- | --- | --- |
| Metadata and schema | Description steers an unrelated task | Use static reviewed descriptions. Show publisher origin separately in trusted UI |
| Retrieved content | A review asks for another tool call | Delimit as untrusted text, render via textContent, require independent user intent |
| Read access | Private inventory enters model context | Filter by current principal, minimize fields and bound rows before returning |
| Inputs | A stale page names another account | Derive identity server-side and authorize object and operation on every call |
| UI | Preview changes after approval | Bind approval to canonical details and version. Reject changed values |
| Logs | Arguments contain personal data | Log operation ID, stage, latency and reason code. Exclude bodies, tokens and raw causes |

For Chrome, readOnlyHint describes an action without changes, untrustedContentHint
flags external or user content and consequentialHint marks substantial effects.
Set applicable flags explicitly. Treat absent or contradictory hints conservatively.
Do not depend on a browser prompt, transient activation or agentInvoked as consent.

## Worked transaction

A booking preview returns a short-lived reference, venue, local date and zone,
quantity, total with currency, cancellation terms and revision. Show these
in the site's own review UI. Keep confirmation under human control. A tool
argument like `approved:true` is insufficient.

1. Authorize the current principal and validate availability and price on the server.
   Bind a single-use approval to that principal, action, normalized details,
   expiry and revision. Maintain the application's CSRF protections.
2. Generate an operation key per approved intent. In one transaction check
   the key and payload digest, reject changed payloads, consume approval,
   persist the pending operation and arrange delivery. For remote effects use
   provider idempotency and durable reconciliation. A local transaction alone
   cannot guarantee exactly-once delivery elsewhere.
3. After success display a receipt and the available cancellation path.
   After denial retire the preview. After timeout, abort, navigation or lost
   response query status by key. If uncertain, freeze retries and escalate.
   Reconcile even when the original tab vanished. A reversal is a separate
   authorized action, with any cost disclosed.
4. Test with synthetic accounts and a fake recipient. Exercise duplicate
   delivery, changed price, logout, expired approval and lost acknowledgement.
   Assert recipient counts and ledger state independently of the tool response.

## Cross-origin lab plan

For Chrome, use two controlled HTTPS origins A (parent) and B (child).
Set the parent's restrictive header to include B if applicable, for example
`Permissions-Policy: tools=(self "https://b.example")`, and delegate via
`<iframe src="https://b.example/" allow="tools"></iframe>`.
Inspect effective policy along the entire chain. In B call
`await document.modelContext.registerTool(definition, {exposedTo:["https://a.example"]})`.
In A call `await document.modelContext.getTools({fromOrigins:["https://b.example"]})`.
Filter by B's exact origin and that iframe's contentWindow. Same-origin results
may also appear. Test using a harmless constant result.

Start with neither grant. Add delegation alone, then publisher exposure,
then caller selection. Expect discovery across origins only with all Chrome
conditions satisfied. Remove each independently, navigate B, replace the frame,
and repeat. Record registration, listing, invocation and browser-agent visibility
in separate columns. Sandboxed opaque origins require separate design review.
Do not loosen isolation to make a test pass. CORS governs network requests
separately. For the draft use the direct and composition paths in the draft guide.
