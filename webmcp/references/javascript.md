# Chrome implementation guide

Target the [imperative API](https://developer.chrome.com/docs/ai/webmcp/imperative-api).
For old `navigator.modelContext`, `provideContext`, `clearContext`,
`unregisterTool` or `modelContextTesting` samples, inspect the build before
porting. Reimplement registration ownership and discovery explicitly.
A global alias may silently ignore unfamiliar dictionary fields.

## Choose the contract

Start from a person’s task. A single `find_departures` accepting a station code
and a local service date beats publishing one tool per widget. Name the timezone,
units, inclusion bounds, ordering, whether it changes the view and what happens
when no service runs. Separate lookup, preview and commit. Avoid arbitrary URL,
selector, JavaScript and generic RPC inputs. Register only tools appropriate
to this route and account.

Use an object schema with properties, descriptions, required keys, enums,
bounds and explicit extra-key policy. Use strings for identifiers with leading
zeros. Distinguish absent, empty and null. Test actual runtime schema dialect
before relying on references, unions, formats or defaults. An optional outputSchema
makes a useful client contract. Verify results even when the platform accepts them.
Return bounded records, units, freshness and a continuation when necessary.
Distinguish empty results from failure. Avoid raw exceptions or HTML.
A server MCP content envelope has no automatic meaning here.

## Publish from an application

The shelf lab is self-contained. For remote data, the following module expects
an application-owned GET endpoint returning `{"count":3}` for a known section.
The server enforces the same allowlist, identity and data scope. This example
assumes a public, read-only aggregate and a fixed same-origin endpoint.

```js
export function mountCounts(report) {
  const api = document.modelContext;
  if (!api?.registerTool) return () => {};
  const owner = new AbortController();
  const ready = (async () => {
    await api.registerTool({
      name: "count_books",
      description: "Read available books in art or maps. Does not reserve books.",
      inputSchema: {type:"object", required:["section"], additionalProperties:false,
        properties:{section:{type:"string",enum:["art","maps"]}}},
      outputSchema: {type:"object", required:["count"],
        properties:{count:{type:"integer",minimum:0}}, additionalProperties:false},
      annotations: {readOnlyHint:true, untrustedContentHint:false},
      async execute(input, {signal} = {}) {
        if (!input || typeof input !== "object" || Array.isArray(input) ||
            Object.keys(input).length !== 1 || !Object.hasOwn(input,"section") ||
            !["art","maps"].includes(input.section)) throw new TypeError("Invalid section");
        const active = AbortSignal.any([owner.signal, AbortSignal.timeout(4000),
          ...(signal ? [signal] : [])]);
        const r = await fetch("/api/count?section=" + encodeURIComponent(input.section),
          {signal:active, redirect:"error", cache:"no-store"});
        if (!r.ok) throw new Error("Count unavailable");
        const {count} = await r.json();
        active.throwIfAborted();
        if (!Number.isSafeInteger(count) || count < 0) throw new Error("Invalid count");
        return {count};
      }
    }, {signal:owner.signal});
  })();
  ready.catch(e => { if (!owner.signal.aborted) report(e.name); });
  api.waitForToolsUntil?.(ready);
  return () => owner.abort();
}
```

Use modern AbortSignal helpers only where supported. Here retiring the owner
also cancels reads by explicit choice. Chrome documents independent registration
and in-flight lifetimes from 153. Passing an owner signal solely to registration
does not implement cancellation of outstanding requests. For expensive work,
check the invocation signal before dispatch and after awaits. Never translate
cancellation into a successful empty result.

**SPA integration.** Register in a client-side effect after hydration.
In React use `useEffect(() => mountCounts(report), [report, accountId])`
with a stable reporter. In Vue store the disposer from onMounted and call
it from onUnmounted. In custom elements pair connected/disconnected callbacks.
Give a shared tool one owner above repeated children. Test mount → cleanup →
remount under development mode. For async setup check the current generation
before publishing. On account change retire old tools, clear cached results
and recheck current permissions at execution. On pageshow after history
restoration compare actual inventory before registering. Keep a working UI
if registration rejects. Chrome documents readiness from 160, so feature-test
it and support later rediscovery.

## Consume without confusing identity

```js
async function readShelf(signal) {
  const api = document.modelContext;
  if (!api?.getTools || !api.executeTool) throw new Error("Use the form");
  const matches = (await api.getTools()).filter(t =>
    t.name === "lookup_shelf" && t.origin === location.origin &&
    (t.source ?? t.window) === window);
  if (matches.length !== 1) throw new Error("Refresh tool inventory");
  const raw = await api.executeTool(matches[0], {section:"maps"}, {signal});
  if (raw === null) throw new Error("Check navigation before retry");
  const result = typeof raw === "string" ? JSON.parse(raw) : raw;
  if (!Number.isSafeInteger(result?.shelf) || result.shelf < 1)
    throw new Error("Unexpected shelf");
  return result.shelf;
}
```

Use a tool object returned by discovery. Do not clone it or choose index zero.
This decoder is specific to a known object contract. Preserve ordinary text.
Chrome documents deprecation of JSON-string **inputs** from 155. A serialized
output does not imply string input. Check null on navigation against the next
page or operation record.

Subscribe to `toolchange` on the context before the first listing. Refresh the
whole list, discard older asynchronous responses with a generation counter,
and remove the listener on teardown. Never execute merely because a list changed.
For model integration, keep a private map from opaque selection IDs to live
handles and verified origin/frame pairs. Send only authorized descriptions and
schemas to an approved model, validate its proposed arguments locally, recheck
the current selection and ask for review where needed. Limit steps, result size
and repetition. Treat result content as data on every subsequent turn.
