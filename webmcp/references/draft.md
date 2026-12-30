# Reading the December 29 community draft

Use [sections 4–5](https://webmachinelearning.github.io/webmcp/) for proposed semantics.
This is a design target. The accompanying lab exercises Chrome's different surface.

| Job | Community draft | Chrome guide |
| --- | --- | --- |
| Owner | secure Window, `window.toolManager` associated with document | `document.modelContext` |
| Publish | one dictionary including lifetime | definition plus options |
| Describe | nested `naturalLanguageProperties` | flat fields |
| Discover | `new ToolSource(targetWindow, options)` | await `getTools(options)` |
| Observe | source's `change` / `onchange` | context's `toolchange` |
| Invoke | `tool.execute(input, options)` | `executeTool(tool, input, options)` |
| Authorize direct access | `exposedToOrigins` | second argument `exposedTo` |
| Frame policy | `tool-composition` for agent composition | `tools` delegation per Chrome guide |

## Producer, consumer and expiry

Proposed same-document example. Check both interfaces before running this
module. Keep the controller for teardown.

```js
const owner = new AbortController();
const source = new ToolSource(window);
const describe = () => console.table(source.tools.map(({name, origin}) => ({name, origin})));
source.addEventListener("change", describe);
const publishing = window.toolManager.registerTool({
  name: "get_scale",
  naturalLanguageProperties: {
    title: "Map scale",
    description: "Read the current scale denominator. No map changes.",
    inputSchema: {type:"object", properties:{}, additionalProperties:false},
    outputSchema: {type:"object", properties:{scale:{type:"integer"}}, required:["scale"]},
    annotations: {effectHint:"none", outputTrustHint:"trusted", audienceHint:"user"}
  },
  signal: owner.signal,
  async execute(input, {signal}) {
    signal.throwIfAborted();
    if (!input || Array.isArray(input) || Object.keys(input).length) throw new TypeError("No arguments");
    return {scale:25000};
  }
});
window.toolManager.waitForToolsUntil(publishing);
await publishing;
describe();
```

In the caller, consult the current list again when it changes. Once the
expected item appears, run this in the same scope on explicit demand.

```js
const match = source.tools.find(t => t.name === "get_scale" &&
  t.source === window && t.origin === location.origin);
if (match) console.log(await match.execute({}, {signal: AbortSignal.timeout(3000)}));
// on teardown
source.removeEventListener("change", describe);
owner.abort();
```

## Member and algorithm notes

- `registerTool` resolves without a value. Supply name and execute. Omitting
  natural language properties permits script-only use and excludes browser-agent
  exposure. If present, provide nonempty description and both schema objects.
  Title and annotations are optional. Schema serialization can fail before registration.
  Use plain data and verify actual values at each boundary.
- Hint vocabulary defaults to `unknown` per axis. Effects can be `none`,
  `modifies` or `consequential`. Output trust can be `trusted` or `untrusted`.
  Audience can be `user` or `developer`. Missing intent differs from declaring
  no effect. Developer audience is no access restriction.
- Duplicate per-document name or inactive owner → `InvalidStateError`.
  Already aborted owner → abort reason. Malformed or insufficiently trustworthy
  exposure URLs → `SecurityError`. Use exact HTTPS origins, including nondefault
  ports. Registration signal removal retires that identity. Reusing its name
  cannot revive a previously fetched handle.
- `waitForToolsUntil(promise)` tracks pending readiness. Call during initialization,
  settle every branch, handle rejection independently and bound slow dependencies.
  Inactive documents can throw. Readiness does not acknowledge a model saw a tool.
- `ToolSource` follows a WindowProxy across navigation. Its frozen list changes
  asynchronously. Inspect initially and on change. `fromOrigins` defaults to
  an empty sequence, with same-origin access implicit. Cross-origin access
  requires both ends. A retained proxy can now refer to another origin.
- Tool snapshots carry name, title, description, origin, nullable source,
  annotations and schema copies. Schema fields can be null for script-only tools.
  Execute takes optional object input and optional options with signal.
  The callback receives an object and execution options with its own signal.
  Use simple data for copied results. Never depend on shared references.
- A thrown or rejected callback becomes `ToolExecutionError`. Inspect sanitized
  `cause`. Distinguish a nested NotFoundError from a top-level NotFoundError
  for a vanished registration. Check inactive caller/target and navigations
  on InvalidStateError. A WindowProxy alone cannot ensure execution across
  separate traversables. Cancellation and unloading race asynchronous completion.
  Reconcile writes using server records.
- For browser-agent visibility, check natural language metadata, effective
  `tool-composition` policy (default self), and `composedUnderAncestorOrigins`
  covering **each** different ancestor origin. The single wildcard entry admits
  any ancestor at this step. Prefer a narrow list. An explicit policy denial
  still wins. Direct document access uses independent origin checks.
  A page observation can become stale between selection and execution.

## Migration discipline

Map semantics explicitly. A Chrome tool without output schema needs a real
result contract before moving its description into the draft. Convert hints
only when evidence warrants it. Split frame delegation into direct access
and agent composition tests. Replace polling by source subscriptions and
retire subscriptions with the view. Never double-register both variants on
one page or assume Chrome form attributes are defined by this draft.
