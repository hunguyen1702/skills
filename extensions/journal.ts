// Pi counterpart of the journal hook in hooks/hooks.json, which runs
// skills/productivity/journal/scripts/journal.py hook. The skill turns logging on and
// off by running that script, which reads PI_SESSION_ID and writes
// .the-broken-skills/journal-log/status.json; this extension only reads that file and adds the
// reminder while logging is on. Both read the reminder text from
// skills/productivity/journal/scripts/reminder.txt.
import { existsSync, readFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";

const skillDir = join(dirname(fileURLToPath(import.meta.url)), "..", "skills", "productivity", "journal");
const skillMd = join(skillDir, "SKILL.md");
const script = join(skillDir, "scripts", "journal.py");
const reminderFile = join(skillDir, "scripts", "reminder.txt");

type Entry = { active: boolean; log: string | null };

function repoRoot(start: string): string {
	let dir = resolve(start);
	for (;;) {
		if (existsSync(join(dir, ".git"))) return dir;
		const parent = dirname(dir);
		if (parent === dir) return resolve(start);
		dir = parent;
	}
}

function entryFor(root: string, session: string): Entry | undefined {
	try {
		const status = join(root, ".the-broken-skills", "journal-log", "status.json");
		return JSON.parse(readFileSync(status, "utf8")).sessions?.[session];
	} catch {
		return undefined;
	}
}

// Same parsing as reminder_blocks() in journal.py: [name] starts a block, "#" lines are
// comments, and a block's lines join into one line.
function reminderBlocks(): Record<string, string> {
	const blocks: Record<string, string[]> = {};
	let name: string | undefined;
	for (const raw of readFileSync(reminderFile, "utf8").split("\n")) {
		const line = raw.trim();
		if (!line || line.startsWith("#")) continue;
		if (line.startsWith("[") && line.endsWith("]")) {
			name = line.slice(1, -1);
			blocks[name] = [];
		} else if (name) {
			blocks[name].push(line);
		}
	}
	return Object.fromEntries(Object.entries(blocks).map(([k, v]) => [k, v.join(" ")]));
}

function fill(text: string, values: Record<string, string>): string {
	return Object.entries(values).reduce((t, [k, v]) => t.replaceAll(`{${k}}`, v), text);
}

export function reminder(entry: Entry): string {
	const blocks = reminderBlocks();
	const where = fill(blocks[entry.log ? "with-log" : "no-log"], { log: entry.log ?? "", script });
	return fill(blocks.active, { skill_md: skillMd, where, log: entry.log ?? "<log path>" });
}

export default function (pi: ExtensionAPI) {
	pi.on("before_agent_start", async (event, ctx) => {
		const entry = entryFor(repoRoot(ctx.cwd), ctx.sessionManager.getSessionId());
		if (!entry?.active) return;
		try {
			event.systemPromptOptions.sections.journal = reminder(entry);
		} catch {
			// a missing or broken reminder.txt must never block the user's prompt
		}
	});
}
