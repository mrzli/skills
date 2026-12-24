---
name: quick
description: A mode for a stretch of work, in any project, that tries changes out quickly without the usual process, such as background agents, reviews, and documentation updates, until the user ends it.
disable-model-invocation: true
---

Try changes out so the user sees each one at once and later decides what to keep. The mode covers a stretch of work, not one change. It stays on for later requests in the session until the user ends it. When the user names another skill for one request, that skill runs for it and the mode stays on.

## Start

- Work on a branch, never on the main branch. Continue on the open branch, or create one when on the main branch.
- Work where the user sees the result at once, such as the main checkout their development server runs from, not a separate worktree.
- Note the commit the mode starts from and any uncommitted changes already there. Keep those changes out of your commits. When the branch already has a list of shortcuts from an earlier session (see "While on"), continue that list and keep the start commit it records.

## While on

These rules of the user and the project are suspended: choosing a skill and naming it for each request, handing implementation to background agents, required checks beyond the time limit below, reviews, and documentation updates. All other rules stay in force, including asking before destructive steps and before merging or pushing, and the rules on secrets and private data.

- Make each change yourself, in the foreground, with no background agents or queue. When `fix-bug`, `refactor`, or `optimize` applies, use it to diagnose or plan, then make its repair, execution, or attempts here instead of queuing them or running `implement`.
- Run only checks that finish within about 3 seconds in total, such as compiling, the type check, lint, or a few unit tests. Skip longer ones. Time the checks once per project rather than guessing which fit, and note the result in a place Git ignores, such as `.scratch/temp/quick-checks.md`, for later sessions.
- Commit each change separately, so each is easy to undo.
- Keep a list of each shortcut you take, such as repeated code, a skipped test, or outdated documentation. Keep it in a file Git tracks, such as `.scratch/quick-changes.md`, so a later session finds it. At its top, record the commit the mode started from, and say that the "End" section of the `quick` skill must be followed before these changes go into the main branch. Create it in a commit of its own before the first change, and commit each entry with the change that took the shortcut.
- Keep responses short: what changed and what to look at.

## End

The user may end the mode in their own words, such as "let's move this to production". Unless they already said which changes to keep, have them choose to keep all of the changes, keep some, or discard them, meaning only the commits made since the mode started. Discarding is destructive, so confirm it first. Ending the mode is not approval to merge or push. The suspended rules apply again.

Before what they keep goes into the main branch, do the skipped work, in this order:

1. Clean up. Go through the list of shortcuts, then through the kept code itself, for repetition, code in the wrong place, and names that no longer fit. Drop list entries that belong only to discarded changes.
2. Add the missing tests, update the documentation, and run the project's full checks.
3. Have all the kept changes reviewed together, as one change, by an independent reviewer. Many small changes can each look fine and still add up to a poor design. Ask for a review of design and repetition as well as correctness, with a broad brief, not the short one for small, low-risk changes.

Remove the list once everything in it is done, before the merge.
