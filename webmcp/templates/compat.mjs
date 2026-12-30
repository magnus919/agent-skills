// Same-document, public, read-only actions. Supply the target window.
// Prefer the deployed document API when both it and a draft shim exist.
export async function publishRead(win, action, {preferDraft = false} = {}) {
  const candidates = [
    ["document", () => win.document?.modelContext],
    ["draft", () => win.toolManager],
    ["navigator", () => win.navigator?.modelContext],
  ];
  if (preferDraft) [candidates[0], candidates[1]] = [candidates[1], candidates[0]];
  let family, api;
  for (const [kind, get] of candidates) {
    const candidate = get();
    if (typeof candidate?.registerTool !== "function") continue;
    family = kind;
    api = candidate;
    break;
  }
  if (!api) return {family: "ui", dispose() {}};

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
  try {
    if (family === "draft") {
      await api.registerTool({name, execute, signal: owner.signal,
        naturalLanguageProperties: {...metadata, annotations: {effectHint: "none"}}});
    } else {
      const tool = {name, execute, ...metadata, annotations: {readOnlyHint: true}};
      if (named) await api.registerTool(tool);
      else await api.registerTool(tool, {signal: owner.signal});
    }
  } catch (error) {
    // Never unregister by name on failure: a duplicate may belong to someone else.
    owner.abort();
    throw error;
  }
  let removed = false;
  return {family, api, dispose() {
    if (removed) return;
    removed = true;
    owner.abort();
    try {
      if (named) api.unregisterTool(name);
    } catch (error) {
      removed = false;
      throw error;
    }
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
