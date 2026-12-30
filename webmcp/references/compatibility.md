# Ship across WebMCP generations

Start with the browsers people actually use. A current stable browser can be
several proposal revisions behind. Even two builds exposing the same method
can disagree about its arguments. Browser name and version help reproduce a
failure. Never use a user-agent string as the dispatch mechanism.

## Establish a support matrix before coding

Ask for the failing build only if you cannot inspect it. Check the site's
browser policy, analytics if authorized, supported embedded clients and the
actual agent. With no target list, cover document, draft, navigator and UI-only
paths by default. Include the affected stable channel in ordinary configuration
before testing flags, trials or polyfills. Do not require users to downgrade.

Record a row per browser, OS, build, profile, origin, frame and agent combination.
Use separate rows for Edge, Chrome, other Chromium products, Firefox, Safari,
WebViews and injected bridges where relevant. An engine family or standards
position cannot fill a row. Mark untested cells unknown.

| Environment | Registration | Page discovery / call | Form | Browser agent | Cleanup / manual UI |
| --- | --- | --- | --- | --- | --- |
| Chrome 159.0.8154.113 macOS fresh headless | No document or draft API observed | unavailable on those paths | unknown | unknown | manual UI to test |
| Same with lab switches | document | window handle, object in, JSON text out | listed | unknown | removal verified, manual UI to test |
| Target production build | record owner and return | record identity and encoding | fill / submit separately | selection and result | verify each |

The first two rows are lab observations, not claims about every Chrome install.
See the evidence log for scope. Repeat on the deployed URL with a synthetic
account. A flag-enabled localhost success cannot close a production failure.

## Change map

[Chrome API history](https://developer.chrome.com/docs/ai/webmcp/updates)
reviewed December 30, 2026. These are change points in Chrome builds,
conditional on exposure. They are neither universal support thresholds nor
a release schedule for other browsers.

| Change point | Compatibility consequence |
| --- | --- |
| 147.0.7721.0 | Context-wide provide/clear removed. Avoid replacing other publishers' tools. Leave bulk-only hosts on manual UI unless explicitly integrated. |
| 148.0.7730.0 and 148.0.7757.0 | Drop toolparamtitle. Registration lifetime moves from unregisterTool(name) to signal. Verify actual disappearance. |
| 149.0.7810.0 | untrustedContentHint added. Treat third-party content as untrusted even without hint support. |
| 150.0.7861.0 through 152.0.7943.0 | Navigator deprecated in favor of document, then removed. Both may be present during transition. |
| 151.0.7922.0 | Registration starts returning a promise. Await either shape. A void return cannot prove another frame sees the tool. |
| 153.0.8009.0 | Callback receives a signal in its options. Default missing options for prior builds. |
| 154.0.8017.0 | consequentialHint added. Keep independent confirmation everywhere. |
| 155.0.8051.0 | Discovered inputSchema changes from JSON text to object after an earlier rollout and reversal. Decode strings only, then validate the schema. |
| 155.0.8052.0 | Page call changes from serialized arguments to object input. Determine independently from schema representation. |
| 156.0.8067.0 and 156.0.8076.0 | Debugging annotation added. Activation and cancellation handlers move from window to document.modelContext. Verify event target on the actual form. |
| 159.0.8140.0 | Optional outputSchema added. Older builds may ignore it. Validate returned data in application code. |
| 160.0.8173.0 and 160.0.8185.0 | Handle window becomes source, followed by readiness support. Retain original handles and guard readiness separately. |
| [December community draft](https://webmachinelearning.github.io/webmcp/) | Window manager, nested natural language metadata, ToolSource and handle execution. This is a separate profile, not a prediction about Chrome 160. |

## One implementation, one active publisher per action

Keep validation, authorization, result shaping and UI in a shared application
function. Adapt the WebMCP boundary. The bundled compat.mjs targets a public
same-document read. Put it beside your page and run this as a module.

```js
import {publishRead} from "./compat.mjs";
const binding = await publishRead(window, {
  name: "read_zoom", description: "Read the map zoom without changing it.",
  inputSchema: {type:"object", properties:{}, additionalProperties:false},
  outputSchema: {type:"object", properties:{zoom:{type:"integer"}}, required:["zoom"]},
  read(input) {
    if (!input || typeof input !== "object" || Array.isArray(input) ||
        Object.keys(input).length) throw new TypeError("No arguments expected");
    const raw = document.querySelector("#map")?.dataset.zoom;
    if (!raw?.trim()) throw new Error("Zoom unavailable");
    const zoom = Number(raw);
    if (!Number.isInteger(zoom) || zoom < 0 || zoom > 24) throw new Error("Zoom unavailable");
    return {zoom};
  }
});
// Retain binding and call binding.dispose() when this route unmounts.
```

- Render the manual control first. Catch setup errors at the application
  boundary and keep the UI usable. The adapter prefers document, then draft,
  then navigator when registerTool is callable. Prefer the draft explicitly
  with a third argument of {preferDraft:true} for a verified draft host.
  Detect injected shims before selection. If a shim masks native discovery,
  disable that shim in your integration or pass only the known native owners.
  Do not patch platform globals.
- Name-based cleanup assumes unique, exclusive ownership. Retire before
  remounting. Pass the combined AbortSignal to cancellable reads. The adapter
  requires AbortSignal.any when an invocation signal is supplied. If signal options are silently ignored, do not keep publishing
  duplicates. Hold that profile out of rollout until teardown works.
- Registration failure, denied policy or an uncertain dispatch is a stop
  condition. Never spray registrations into every namespace. Test another
  profile on a clean fixture, then configure the working choice on fresh load.
  If registration succeeds but the actual agent cannot see it, compare a
  single harmless sentinel per isolated profile. Check trial eligibility,
  frame policy and agent integration before changing the site.
- For imperative fallback to an unsupported form, reuse its validation and
  review step. Enable either the annotated form or its equivalent JS action
  according to verified form support. Check the generated list for duplicates.
  JS API presence and arbitrary HTML attributes do not prove form recognition.
- For cross-origin or consequential tools, qualify exposure rules and consent
  per generation first. If a required control is absent, keep that action
  manual. Never downgrade permissions to regain discovery.

## Caller qualification and regression

Use the matching discovery mechanism from the JavaScript or draft guide.
Some older publishers have no page caller. Verify those with the intended
browser agent or inspector. Do not turn a test-only interface into a product dependency.

Use a private, side-effect-free echo action with a unique expected value.
On independent fixture runs compare object and JSON-string input and inspect
what the callback received. Record successful encoding with the integration
profile. Feed the original verified handle and that encoding to
`invokeRead(binding, handle, input, "object")` or its "json" variant.
Draft handles use execute directly. Decode results according to the action
contract independently. Never catch a production TypeError and replay in
another encoding. A callback may throw after performing its work.

Test absence, partial APIs, overlapping generations, denied registration,
duplicate mount, stale handles, missing callback signal, cleanup and ordinary
keyboard use. Check callback counts, rendered effects and agent-visible
results. Keep older paths until the supported fleet has moved and a canary
confirms parity. Roll back by disabling the affected publisher, restoring the
last verified profile on reload and keeping manual UI available.

### Adapter verification, December 30

In a temporary copy of the shelf fixture, inline compat.mjs in the module,
publish lookup_shelf with lookup as the read handler, select the current
window's handle, invokeRead with object encoding and dispose. Using the probe
on macOS Chrome 159.0.8154.113, all three fresh default runs selected UI
and all three experimental runs selected document, returned shelf 9 for maps
and removed only the JS tool. This checks path selection, not manual interaction.
Navigator and draft coverage comes from API doubles only.
