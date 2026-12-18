// Pi counterpart of the setup-the-broken-skills SessionStart hook in hooks/hooks.json.
// Both run `setup.py hook`, which prints one line per config doc in the repo's
// .the-broken-skills/ folder, so Pi and the other agents get the same text from
// one source. The block is read once per session start or /reload, then put into
// the system prompt as its own section, where it survives compaction.
import { execFileSync } from "node:child_process";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";

export const script = join(
	dirname(fileURLToPath(import.meta.url)),
	"..",
	"skills",
	"engineering",
	"setup-the-broken-skills",
	"scripts",
	"setup.py",
);

export function configBlock(cwd: string): string {
	try {
		return execFileSync("python3", [script, "hook"], {
			input: JSON.stringify({ cwd }),
			encoding: "utf8",
			timeout: 5000,
		}).trim();
	} catch {
		// no python3 or a broken script must never block the session
		return "";
	}
}

export default function (pi: ExtensionAPI) {
	let block = "";

	pi.on("session_start", async (_event, ctx) => {
		block = configBlock(ctx.cwd);
	});

	pi.on("before_agent_start", async (event) => {
		if (!block) return;
		event.systemPromptOptions.sections["the-broken-skills"] = block;
	});
}
