import { mkdirSync, mkdtempSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import { beforeEach, describe, expect, it } from "vitest";
import contextWatch, { message, stateFile } from "../extensions/context-watch.js";
import { mockPi } from "./helpers/mock-pi.js";

function ctx(tokens: number | null, session = "s1") {
	const notes: string[] = [];
	return {
		notes,
		value: {
			hasUI: true,
			getContextUsage: () => ({ tokens, contextWindow: 1_000_000, percent: null }),
			sessionManager: { getSessionId: () => session },
			ui: { notify: (text: string) => notes.push(text) },
		},
	};
}

async function notesFor(tokens: number | null, session = "s1") {
	const { pi, emit } = mockPi();
	contextWatch(pi);
	const c = ctx(tokens, session);
	await emit("before_agent_start", {}, c.value);
	return c.notes;
}

beforeEach(() => {
	process.env.HOME = mkdtempSync(join(tmpdir(), "context-watch-"));
});

function mark(session: string) {
	mkdirSync(dirname(stateFile()), { recursive: true });
	writeFileSync(stateFile(), JSON.stringify({ sessions: { [session]: Date.now() / 1000 } }));
}

describe("context-watch extension", () => {
	it("stays quiet for a session not marked as planning", async () => {
		expect(await notesFor(300_000)).toEqual([]);
	});

	it("warns a marked session past the limit", async () => {
		mark("s1");
		expect(await notesFor(300_000)).toEqual([message(300_000)]);
		expect(message(300_000)).toContain("300K");
	});

	it("stays quiet under the limit, after compaction, and for other sessions", async () => {
		mark("s1");
		expect(await notesFor(200_000)).toEqual([]);
		expect(await notesFor(null)).toEqual([]);
		expect(await notesFor(300_000, "other")).toEqual([]);
	});
});
