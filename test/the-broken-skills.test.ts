import { execFileSync } from "node:child_process";
import { mkdirSync, mkdtempSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { beforeEach, describe, expect, it } from "vitest";
import extension, { script } from "../extensions/the-broken-skills.js";
import { mockPi } from "./helpers/mock-pi.js";

let root: string;

function agentStartEvent() {
	return { systemPromptOptions: { sections: {} as Record<string, string> } };
}

async function sectionsFor(cwd: string) {
	const { pi, emit } = mockPi();
	extension(pi);
	await emit("session_start", { reason: "startup" }, { cwd });
	const event = agentStartEvent();
	await emit("before_agent_start", event, { cwd });
	return event.systemPromptOptions.sections;
}

beforeEach(() => {
	root = mkdtempSync(join(tmpdir(), "the-broken-skills-"));
	mkdirSync(join(root, ".git"));
	mkdirSync(join(root, "sub"));
});

describe("the-broken-skills extension", () => {
	it("adds nothing when the repo is not set up", async () => {
		expect(await sectionsFor(join(root, "sub"))).toEqual({});
	});

	it("adds the same block the Claude Code and Codex hook prints", async () => {
		const folder = join(root, ".the-broken-skills");
		mkdirSync(folder);
		writeFileSync(join(folder, "issue-tracker.md"), "# Issue tracker: GitHub\n");
		writeFileSync(join(folder, "domain.md"), "# Domain Docs\n");

		const hookOutput = execFileSync("python3", [script, "hook"], {
			input: JSON.stringify({ cwd: join(root, "sub") }),
			encoding: "utf8",
		}).trim();
		const section = (await sectionsFor(join(root, "sub")))["the-broken-skills"];

		expect(section).toBe(hookOutput);
		expect(section).toContain("- Issue tracker: GitHub. See `.the-broken-skills/issue-tracker.md`.");
		expect(section).not.toContain("triage-labels.md");
	});
});
