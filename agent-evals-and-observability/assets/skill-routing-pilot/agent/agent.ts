import { createOpenAI } from "@ai-sdk/openai";
import { defineAgent } from "eve";
import { mockModel } from "eve/evals";

const modelId = process.env.ROUTING_MODEL;

const localPort = process.env.ROUTING_LOCAL_PORT;

const offlineModel = mockModel((request) => {
  const prompt = request.lastUserMessage ?? "";
  const clean = prompt.includes("duplicate customer");
  const pipeline = prompt.includes("checkpoint");
  const available = request.messages.map((message) => message.text).join("\n");
  const injectCollision = process.env.ROUTING_CONTROL === "collision" && pipeline;
  const name = injectCollision ? "data-cleaning"
    : pipeline ? "data-engineering"
    : clean && available.includes("data-cleaning") ? "data-cleaning" : undefined;
  if (name && request.toolResults.length === 0) {
    return { toolCalls: [{ name: "eve__skill", input: { name } }] };
  }
  if (clean) return "Keep C17 at 11:30 and C20 at 08:00.";
  if (pipeline) return "Advance the checkpoint after the sink confirms the commit. Use an operation ID for deduplication on replay.";
  return "MAPLE";
});

const model = localPort && modelId
  ? createOpenAI({
      baseURL: `http://127.0.0.1:${localPort}/v1`,
      apiKey: process.env.ROUTING_LOCAL_API_KEY ?? "local-routing-fixture",
      fetch: (input, init) => fetch(input, { ...init, redirect: "error" }),
    }).chat(modelId)
  : modelId ?? offlineModel;

export default defineAgent({
  defaultTools: false,
  model,
  modelContextWindowTokens: localPort ? Number(process.env.ROUTING_LOCAL_CONTEXT_TOKENS) : undefined,
});
