// Pi counterpart of the context-watch hook in hooks/hooks.json, which runs
// skills/engineering/shape/scripts/context_watch.py hook. The planning skills mark a session by
// running that script, which reads PI_SESSION_ID and writes ~/.cache/hungnguyen-skills/context-watch.json;
// this extension only reads that file and warns the user once the context passes LIMIT.
// LIMIT and the message match context_watch.py; keep the two in step.
import { readFileSync } from "node:fs";
import { homedir } from "node:os";
import { join } from "node:path";
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";

export const LIMIT = 250_000;

export function stateFile(): string {
	return join(homedir(), ".cache", "hungnguyen-skills", "context-watch.json");
}

function isMarked(session: string): boolean {
	try {
		return session in (JSON.parse(readFileSync(stateFile(), "utf8")).sessions ?? {});
	} catch {
		return false;
	}
}

export function message(tokens: number): string {
	return `Planning context is at ${Math.floor(tokens / 1000)}K tokens, past the 250K where planning stays sharp: consider a handoff to a new session.`;
}

export default function (pi: ExtensionAPI) {
	pi.on("before_agent_start", async (_event, ctx) => {
		// tokens is null right after compaction, until the next answer.
		const tokens = ctx.getContextUsage()?.tokens;
		if (tokens == null || tokens <= LIMIT || !ctx.hasUI) return;
		if (!isMarked(ctx.sessionManager.getSessionId())) return;
		ctx.ui.notify(message(tokens), "warning");
	});
}
