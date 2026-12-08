import { appendFileSync } from "node:fs";
import { defineAgent } from "eve";
import { mockModel } from "eve/evals";

export default defineAgent({
  model: mockModel((request) => {
    appendFileSync(process.env.EVE_FIXTURE_SINK!, JSON.stringify({
      type: "model", messages: request.userMessages,
    }) + "\n");
    const message = request.lastUserMessage ?? "";
    const completed = request.toolResults.at(-1);
    if (completed) return String(completed.output);
    if (message.includes("fixture-approval")) {
      return { toolCalls: [{ name: "fixture_approval", input: { value: "approved-marker" } }] };
    }
    if (message.includes("fixture-typed") || message.includes("fixture-code")) {
      return { toolCalls: [{
        name: "fixture_probe", input: { sandbox: message.includes("fixture-code") },
      }] };
    }
    return "Fixture reply: " + message;
  }),
});
