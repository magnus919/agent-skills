// Same-document, public, read-only actions. Supply the target window.
// Prefer the deployed document API when both it and a draft shim exist.
export async function publishRead(win, action, {preferDraft = false} = {}) {
  const candidates = [
    ["document", win.document?.modelContext],
    ["draft", win.toolManager],
    ["navigator", win.navigator?.modelContext],
  ];
  if (preferDraft) [candidates[0], candidates[1]] = [candidates[1], candidates[0]];
  const selected = candidates.find(([, api]) => typeof api?.registerTool === "function");
  if (!selected) return {family: "ui", dispose() {}};

  const [family, api] = selected;
  const {name, description, inputSchema, outputSchema, read} = action;
  if (!name || !description || !inputSchema || !outputSchema || typeof read !== "function")
    throw new TypeError("Incomplete read contract");
  const owner = new AbortController();
  const metadata = {description, inputSchema, outputSchema};
  const execute = async (input, {signal} = {}) => {
    owner.signal.throwIfAborted();
    signal?.throwIfAborted();
    const active = signal ? AbortSignal.any([owner.signal, signal]) : owner.signal;
    const value = await read(input, active);
    owner.signal.throwIfAborted();
    signal?.throwIfAborted();
    return value;
  };
  const named = family === "navigator" && typeof api.unregisterTool === "function";
  if (family === "draft") {
    await api.registerTool({name, execute, signal: owner.signal,
      naturalLanguageProperties: {...metadata, annotations: {effectHint: "none"}}});
  } else {
    const tool = {name, execute, ...metadata, annotations: {readOnlyHint: true}};
    if (named) await api.registerTool(tool);
    else await api.registerTool(tool, {signal: owner.signal});
  }
  let removed = false;
  return {family, api, dispose() {
    if (removed) return;
    owner.abort();
    if (named) api.unregisterTool(name);
    removed = true;
  }};
}

// Use only after the caller verifies the live handle, origin and frame.
// Determine encoding with an isolated echo fixture before using real data.
export function invokeRead(binding, tool, input, encoding) {
  if (binding.family === "draft") return tool.execute(input);
  if (!["document", "navigator"].includes(binding.family) ||
      typeof binding.api?.executeTool !== "function")
    throw new Error("No page caller");
  if (!["object", "json"].includes(encoding)) throw new Error("Unknown argument encoding");
  return binding.api.executeTool(tool, encoding === "json" ? JSON.stringify(input) : input);
}
