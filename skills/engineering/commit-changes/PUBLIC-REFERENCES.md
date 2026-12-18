# Public References

How to name work and point to sources in text that others read later in the repo or on the code host: branch names, commit messages, merge messages, code comments, and docs in the repo. Each reader must understand what the text refers to without opening another source to decode it.

## Branch names, commit messages, and merge messages

Say what the code change does, in the terms the code and its domain use, so a reader scanning a branch list or `git log` sees the work at once. Keep ticket numbers, task codes, phase names, and spec decision labels out of them: a code means nothing until the reader looks it up, and the PR body already carries the link.

Bad:

```
03-token-refresh
fix: implement #42
feat(auth): apply D7 from P2
```

Good:

```
feat/refresh-expired-tokens
fix(auth): refresh expired tokens
feat(auth): retry the refresh once before logging out
```

## Code comments and docs in the repo

Name each thing by its exact term, or by a short phrase that says what it is. A task code in a comment reads like a domain term or an unknown acronym, and the reader cannot tell which.

Point to a doc in the repo by its path relative to the file you write in. Point to an outside source by the full URL of the page that holds the knowledge.

## Only what every reader can open

Refer only to sources that everyone working on the codebase can open: files committed to the repo, the shared issue tracker, and public URLs. Files outside the repo or ignored by git (such as local planning files, session logs, or notes), chat sessions, and personal tools stay out. When a fact from such a source matters, write the fact itself.
