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

- Make each change yourself, in the foreground, with no background agents or queue, except to finish a batch (see "Finish a batch in the background"). When `fix-bug`, `refactor`, or `optimize` applies, use it to diagnose or plan, then make its repair, execution, or attempts here instead of queuing them or running `implement`.
- Run only checks that finish within about 3 seconds in total, such as compiling, the type check, lint, or a few unit tests. Skip longer ones. Time the checks once per project rather than guessing which fit, and note the result in a place Git ignores, such as `.scratch/temp/quick-checks.md`, for later sessions.
- Commit each change separately, so each is easy to undo.
- Keep a list of each shortcut you take, such as repeated code, a skipped test, or outdated documentation. Keep it in a file Git tracks, such as `.scratch/quick-changes.md`, so a later session finds it. At its top, record the commit the mode started from, and say that the "End" section of the `quick` skill must be followed before these changes go into the main branch. Create it in a commit of its own before the first change, and commit each entry with the change that took the shortcut.
- Keep responses short: what changed and what to look at.

## Finish a batch in the background

When the user asks to make the changes so far ready for the main branch, tell from their words whether they go on working:

- **They go on**, such as "finish this in the background, and let's continue", or a request to finish that comes with a new change: finish the batch as below. The mode stays on.
- **They are done**, such as "let's move this to production, I'm off": follow "End".
- **Their words leave it open:** do not ask. Finish the batch as below, and say in one line that they can go on with quick changes meanwhile.

Their quick work stays in the main checkout, on its branch. Finish one batch at a time, and merge it before starting the next.

1. Settle which changes to keep, as "End" says. "Finish this batch" means all of them. Remove discarded changes in the main checkout first, so the batch ends at a commit that holds only what they keep. Note that commit.
2. Start one background agent in its own worktree, on a new branch from that commit. Brief it as `queue-work` briefs an implementer, on the most capable model, to do the numbered steps of "End" for the batch and then remove the list of shortcuts on its branch.
3. In the main checkout, start the list over in a commit of its own, with the end of the batch as the new start commit. Record the batch's branch there too, until it is merged, so a later session finds it.
4. Tell the user in one line that new changes to the code being cleaned up make it harder to combine the two later, and that the full checks can slow the machine down.
5. When the agent is done, report the result. Merging and pushing still wait for the user's word.
6. After the merge, rebase only the commits after the end of the batch onto the main branch, such as with `git rebase --onto <main> <end of batch>`. In a conflict on the list, keep the newer list. For other conflicts and for commits already pushed, follow the user's rules for Git. Without such rules, ask. Then run the quick checks again, set the list's start commit to the main branch's commit you rebased onto, and remove the batch's branch from the list.

## End

The user may end the mode in their own words. If a batch is still being finished in the background, complete and merge it first, then follow this section for the newer changes. Unless they already said which changes to keep, have them choose to keep all of the changes, keep some, or discard them, meaning only the commits made since the mode started. Discarding is destructive, so confirm it first. Ending the mode is not approval to merge or push. The suspended rules apply again.

Before what they keep goes into the main branch, do the skipped work, in this order:

1. Clean up. Go through the list of shortcuts, then through the kept code itself, for repetition, code in the wrong place, and names that no longer fit. Drop list entries that belong only to discarded changes.
2. Add the missing tests, update the documentation, and run the project's full checks.
3. Have all the kept changes reviewed together, as one change, by an independent reviewer. Many small changes can each look fine and still add up to a poor design. Ask for a review of design and repetition as well as correctness, with a broad brief, not the short one for small, low-risk changes.

Remove the list once everything in it is done, before the merge.
