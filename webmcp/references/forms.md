# Chrome forms and human review

Use [Chrome's declarative guide](https://developer.chrome.com/docs/ai/webmcp/declarative-api)
and inspect the generated tool in your build. The [forms explainer](https://github.com/webmachinelearning/webmcp/blob/main/declarative-api-explainer.md)
is proposal context. Do not infer interoperable HTML support.

## Minimal enhancement

```html
<form action="/catalog" method="get" toolname="search_catalog"
      tooldescription="Prepare a catalog search for review. Submit to see results.">
  <label for="term">Title words</label>
  <input id="term" name="q" required maxlength="80"
         toolparamdescription="Words in a title, without an author name">
  <label>Collection
    <select name="collection" required>
      <option value="">Choose collection</option>
      <option value="main">Main branch</option>
      <option value="west">West branch</option>
    </select>
  </label>
  <button type="submit">Search</button>
  <button type="reset">Clear</button>
</form>
```

1. Verify ordinary submission first. This example expects a server route.
   Use the lab for a standalone local response. Supply both tool attributes.
   Removing either retires the form tool. Use unique names across JS and HTML.
2. Inspect the derived schema after rendering. Match control `name` to the
   parameter, rather than relying on its DOM id. Check required state, option
   values versus visible labels and descriptions. Chrome describes a fallback
   from toolparamdescription to associated label then aria-description.
   Retain accessible names independently.
3. Test valid, missing and invalid inputs. Compare actual UI values, FormData
   and the backend request. Check numeric boundaries and date locale, unchecked
   checkboxes, grouped radios, repeated names, multiple select, disabled or
   unnamed controls and dynamically added options individually. A form's wire
   representation can differ from schema types. Keep secrets out of metadata.
   Keep file selection and credentials under direct user control.
4. Default to fill and review. `toolautosubmit` is a boolean attribute.
   Remove it to disable it, including when a framework emits the string false.
   Reserve automation for reviewed low-risk actions. Check focus, keyboard
   correction, cancel/reset, validation feedback and exactly one request.
5. For native navigation let the browser submit. For same-page results use
   the lab's submit pattern. Call preventDefault first and respondWith during
   dispatch for an agent invocation, passing the promise immediately. Awaiting
   work before responding can lose the event. Do not trigger another submit.

```js
function bindSearch(form, runSearch, render, showError) {
  let generation = 0;
  form.addEventListener("reset", () => { generation++; });
  form.addEventListener("submit", event => {
    const current = ++generation;
    event.preventDefault();
    const fields = new FormData(form, event.submitter);
    const work = Promise.resolve().then(() => runSearch(fields))
      .then(result => { if (current === generation) render(result); return result; });
    work.catch(() => { if (current === generation) showError("Search unavailable"); });
    if (event.agentInvoked && typeof event.respondWith === "function")
      event.respondWith(work);
  });
}
```

Use a native listener when framework events omit these members. Preserve a
manual retry and an accessible status region. Native constraint validation may
prevent submit entirely. Check invalid events before debugging the handler.
With controlled inputs confirm rendered state survives the next render.

## Visible interaction

Listen on document.modelContext for `toolactivated` and `toolcancel`, using
`event.toolName` to identify the form. These notifications are noncancelable.
Use them to update status, never to authorize or infer completion. Check reset
and user edits. Add styles without removing normal focus outlines.

```css
form:tool-form-active { outline: 3px solid CanvasText; }
button:tool-submit-active { text-decoration: underline; }
```

For a multi-step wizard expose only the active step. Make the next screen
show the accumulated draft and an explicit final decision. Avoid hiding the
last action behind a harmless-sounding “continue”.
