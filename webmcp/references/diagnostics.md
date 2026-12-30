# Reproduce before changing the application

From the skill directory, use a trusted absolute Chrome binary path.

```sh
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CHROME" --version
python3 scripts/probe.py --chrome "$CHROME"
python3 scripts/probe.py --chrome "$CHROME" --experimental
python3 -B scripts/test_probe.py
```

The script serves only the lab on a random loopback port, launches headless
Chrome with an isolated temporary profile in the working directory and waits
up to 15 seconds for the page report. Experimental mode requests WebMCPTesting,
WebMCP and WebMCPDeclarative together. Chrome can ignore feature names.
Exit 0 requires secure context, registration, both names, maps → shelf 9
and removal of the JS tool. Exit 1 means incomplete evidence or mismatch.
Exit 2 indicates setup/report failure. No model is involved. Use a dedicated
writable directory. The script launches a browser and does not guarantee
network isolation. Never point it at an untrusted executable.

## Interactive checks

Serve a copy of the template directory alone with
`python3 -m http.server 8080 --bind 127.0.0.1 --directory templates`.
Open `http://127.0.0.1:8080/lab.html` without the test hash so tools persist.
Use a disposable browser profile. Compare defaults with the testing flag
`chrome://flags/#enable-webmcp-testing` where available, relaunching after changes.
Check [Application → WebMCP](https://developer.chrome.com/docs/devtools/application/webmcp).
Inspect the owning frame, descriptions, schemas, arguments and response.
Try the ordinary form (art → 7), then invoke find_shelf with maps, check
prefill and review, submit and check shelf 9. Repeat with reset.
Stop the server with Ctrl-C. Discard the test profile.

```js
console.table({
  secure: isSecureContext, origin: location.origin, topLevel: self === top,
  draft: !!window.toolManager, source: typeof window.ToolSource,
  chrome: !!document.modelContext, legacy: !!navigator.modelContext
});
const ctx = document.modelContext;
for (const method of ["registerTool","getTools","executeTool","waitForToolsUntil"])
  console.log(method, typeof ctx?.[method]);
```

## Isolate the first divergence

| Symptom | Next observation | Repair or stop condition |
| --- | --- | --- |
| API absent | Compare secure top-level loopback and deployed origin, exact browser channel, trial token scope, date and policies | Correct eligibility or keep UI fallback. A polyfill does not prove native support |
| API exists, no listing | Check registration promise, capability per method, page vs isolated extension world and selected frame | Await registration and rediscover on change. Check distinct origin grants |
| Duplicate after navigation | Count owners, log mount and cleanup generations | Dispose one owner before remount. Recheck restored pages |
| Only JS listed | Compare fully rendered form with lab, both attributes, feature set and naming collisions | Isolate missing declarative support before changing schema |
| Tool parameter type error | Inspect the selected handle and field names | Pass the actual discovered object. Check window versus source and an empty match |
| Input rejected | Compare schema, object vs encoded string, value vs label, required keys and form validity | Reduce to one valid input and vary one field at a time |
| Pending forever | Check readiness promises, form review, synchronous respondWith binding, fetch completion | Settle failures, expose waiting state and bound remote calls |
| Empty or odd output | Record type, navigation and serialization separately | Decode only known contracts. Remove cycles and BigInt. Reconcile unknown writes |
| Listed but never selected | Compare browser agent support, metadata, policy, ambiguity and current task | Test explicit harmless intent with one eligible tool. Do not promise selection |
| Old result overwrites current view | Compare account, route and request generation at completion | Discard late UI updates and reconcile server effects independently |

## Acceptance and rollout

Run no-support, default and enabled cohorts. For each record build, OS, origin,
flags, frame, principal, expected inventory, observed argument/result types,
UI and server effect count. Repeat on refresh, back/forward, two tabs,
offline, timeout, cancellation and role change. Verify keyboard access and
manual recovery with JS tool registration disabled. Exercise malformed input
directly against the handler as well as through the consumer.

With an authorized agent and synthetic data, compare “which shelf holds maps?”
(immediate lookup), “prepare a search but wait” (fill only) and “tell me about
the library” (no necessary action). Record choice, arguments, receipt and
unwanted effects separately. Vary wording and order. Keep failing traces redacted.

Canary reads first. Monitor registration failures per attempt, invocation
failures per call, unexpected writes and fallback completion by build.
Disable exposure on unexpected effects, revoke registrations and form metadata,
preserve ordinary UI, reconcile in-flight operations and retest. Removing
a flag cannot undo a transaction.
