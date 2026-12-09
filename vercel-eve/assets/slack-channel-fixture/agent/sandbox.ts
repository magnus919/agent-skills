import { appendFileSync } from "node:fs";
import { defineSandbox } from "eve/sandbox";
import { JustBashSandbox } from "eve/sandbox/just-bash";

export const environment = JustBashSandbox.environment();

export default defineSandbox(async () => {
  const sandbox = await environment.open();
  appendFileSync(process.env.EVE_FIXTURE_SINK!, '{"type":"sandbox-open"}\n');
  return sandbox;
});
