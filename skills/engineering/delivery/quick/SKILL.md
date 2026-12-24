---
name: quick
description: A mode for a stretch of work, in any project, that tries changes out quickly without the usual process, such as background agents, reviews, and documentation updates, until the user ends it.
disable-model-invocation: true
---

Try changes out so the user sees each one at once and later decides what to keep. The mode covers a stretch of work, not one change. It stays on for later requests in the session until the user ends it. When the user names another skill for one request, that skill runs for it and the mode stays on.

## Start

- Work on a branch, never on the main branch. Continue on the open branch, or create one when on the main branch.
- Work where the user sees the result at once, such as the main checkout their development server runs from, not a separate worktree.
- Note the commit the mode starts from and any uncommitted changes already there. Keep those changes out of your commits.

## While on

These rules of the user and the project are suspended: choosing a skill and naming it for each request, handing implementation to background agents, required checks beyond the time limit below, reviews, and documentation updates. All other rules stay in force, including asking before destructive steps and before merging or pushing, and the rules on secrets and private data.

- Make each change yourself, in the foreground, with no background agents or queue. When `fix-bug`, `refactor`, or `optimize` applies, use it to diagnose or plan, then make its repair, execution, or attempts here instead of queuing them or running `implement`.
- Run only checks that finish within about 3 seconds in total, such as compiling, the type check, lint, or a few unit tests. Skip longer ones. Time the checks once per project rather than guessing which fit, and note the result in `.scratch/temp/quick-checks.md`, or the project's place for temporary files, for later sessions.
- Commit each change separately, so each is easy to undo.
- Keep responses short: what changed and what to look at.

## End

When the user ends the mode, have them choose to keep all of the changes, keep some, or discard them, meaning only the commits made since the mode started. Discarding is destructive, so confirm it first. The suspended rules apply again. Before what they keep goes into the main branch, do the skipped work: the project's full checks, an independent review, documentation, and missing tests.
