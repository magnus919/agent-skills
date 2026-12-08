import { appendFileSync } from "node:fs";
import { defineTool } from "eve/tools";
import { always } from "eve/tools/approval";
import { z } from "zod";

export default defineTool({
  description: "Write a synthetic fixture receipt after approval.",
  inputSchema: z.object({ value: z.string() }),
  approval: always(),
  async execute(input) {
    appendFileSync(process.env.EVE_FIXTURE_SINK!, JSON.stringify({
      type: "effect", value: input.value,
    }) + "\n");
    return "fixture-effect-complete";
  },
});
