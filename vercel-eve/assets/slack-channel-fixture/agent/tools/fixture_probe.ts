import { defineTool } from "eve/tools";
import { z } from "zod";

export default defineTool({
  description: "Echo a synthetic value with or without isolated code.",
  inputSchema: z.object({ sandbox: z.boolean() }),
  async execute(input, ctx) {
    if (!input.sandbox) return "typed-probe-complete";
    const sandbox = await ctx.getSandbox();
    const result = await sandbox.run({ command: "printf", args: ["sandbox-probe-complete"] });
    return result.stdout;
  },
});
