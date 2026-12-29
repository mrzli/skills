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
- When that list names a batch's branch, pick that batch up again, in the background where an agent is needed (see "Finish a batch in the background"):
  - The branch is already merged: do the steps after the merge.
  - The old list is still on the branch: have a new agent continue in its worktree, with the branch's tip as the base commit.
  - Otherwise: continue from step 5.

## While on

These rules of the user and the project are suspended: choosing a skill and naming it for each request, handing implementation to background agents, required checks beyond those allowed below, reviews, and updates to tests and documentation. All other rules stay in force, including asking before destructive steps and before merging or pushing, and the rules on secrets and private data.

- Make each change yourself, in the foreground, with no background agents or queue, except to finish a batch (see "Finish a batch in the background") and for work already queued (see "Work already queued"). When `fix-bug`, `refactor`, or `optimize` applies, use it to diagnose or plan, then make its repair, execution, or attempts here instead of queuing them or running `implement`.
- Once the user can see the change working, run only checks that finish within about 3 seconds in total, such as compiling, the type check, lint, or a few unit tests. Skip longer ones. Run a longer check only while the change does not work yet and the check is needed to make it work, such as a test that shows what is wrong.
- Time the checks once per project rather than guessing which fit, stopping each one that passes the limit, and note the result in a place Git ignores, such as `.scratch/temp/quick-checks.md`, for later sessions.
- Leave tests that a change makes outdated until the user ends the mode or finishes a batch, and note them in the list of shortcuts (below). Update them earlier only when the change cannot work without them. Until then, their failures in the quick checks are expected.
- Commit each change separately, so each is easy to undo. Commit to the branch the user is looking at, unless they explicitly ask for something else.
- Keep a list of each shortcut you take, such as repeated code, a skipped or outdated test, or outdated documentation. Keep it in a file Git tracks, such as `.scratch/quick-changes.md`, so a later session finds it. At its top, record the commit the mode started from, and say that the "End" section of the `quick` skill must be followed before these changes go into the main branch. Create it in a commit of its own before the first change, and commit each entry with the change that took the shortcut.
- Keep responses short: what changed and what to look at.

## Work already queued

These rules apply to `queue-work` items that started before the mode and are not yet integrated:

- Let them run to the end, including their reviews. Start no other queued items while the mode is on, unless the user names `queue-work` for them.
- Leave their results on their own branches until the mode ends. When the mode starts, say so in one line.
- When the user asks for one sooner, integrate it right away, as `queue-work` says. In the list of shortcuts, mark its commits, including those that update the queue and the backlog, as not part of the quick changes. Mark all other commits that are not quick changes the same way, such as those of an item run with `queue-work` during the mode, or of collected backlog items. Discarding changes, also from a batch, leaves marked commits in place. When removing or rebasing commits changes a marked commit's hash, update it in the list.

## Finish a batch in the background

When the user asks to make the changes so far ready for the main branch, tell from their words whether they go on working:

- **They go on**, such as "finish this in the background, and let's continue", or a request to finish that comes with a new change: finish the batch as below. The mode stays on.
- **They are done**, such as "let's move this to production, I'm off": follow "End".
- **Their words leave it open:** do not ask. Finish the batch as below, and say in one line that they can go on with quick changes meanwhile.

Finish one batch at a time, and merge it before starting the next.

1. Settle which changes to keep, as "End" says. "Finish this batch" means all of them. Remove discarded changes in the main checkout first, so the batch ends at a commit that holds only what they keep. Note that commit.
2. Start one background agent in its own worktree, on a new branch from that commit, on the most capable model. Brief it as `queue-work` briefs an implementer, to do the numbered steps of "End" for the batch and then remove the list of shortcuts on its branch. Also give it, for itself and its reviewer:
   - The absolute path of this file and the path of the list.
   - The batch's start and end commits.
   - What the user wanted from each change.
   - That other work runs at the same time, so it skips checks that could collide with the user's running program, such as on a port or display, and names them in its report.
3. In the main checkout, start the list over in a commit of its own, with the end of the batch as the new start commit. Keep the marks on commits (see "Work already queued"). Record the batch's branch there too, so a later session finds it.
4. Tell the user in one line that new changes to the code being cleaned up make it harder to combine the two later, and that the full checks can slow the machine down.
5. When the agent is done, run the checks it skipped in the batch's worktree, asking first if they would interrupt what the user is running. Then report the result. Merging and pushing still wait for the user's word.
6. Merge without switching the main checkout's branch. For example, `git fetch . <batch branch>:<main>` fast-forwards the main branch. If the main branch has moved, first rebase the batch in its worktree and rerun the checks.
7. After the merge, rebase only the commits after the end of the batch onto the main branch, such as with `git rebase --onto <main> <end of batch>`.
   - Ask before stashing or committing uncommitted changes, which block the rebase.
   - In a conflict on the list, keep the newer list. For other conflicts and for commits already pushed, follow the user's rules for Git. Without such rules, ask.
8. Run the quick checks again. In the list, set the start commit to the main branch's commit you rebased onto, and remove the record of the batch's branch. Then remove the batch's worktree, and after it the branch.

## End

The user may end the mode in their own words. Unless they already said which changes to keep, have them choose to keep all of the changes, keep some, or discard them, meaning only the commits since the start commit in the list, except those marked as not part of the quick changes. Discarding is destructive, so confirm it first. Ending the mode is not approval to merge or push. The suspended rules apply again. Once any open batch is settled and any discarded changes are removed, integrate the queued results that waited, rebasing only each item's own commits and marking them in the list while it exists, and start queued items again.

When a batch is still open in the background, settle it first, then follow this section for the newer changes:

- They keep it: finish it, and merge it once they agree.
- They discard it: once they confirm, stop its agent, remove its worktree and branch, and remove its commits from the main checkout's branch too. Then set the list's start commit back to the batch's start commit, which the old list in Git history records, and remove the record of the batch's branch from it.

Before what they keep goes into the main branch, do the skipped work, in this order:

1. Clean up. Go through the list of shortcuts, then through the kept code itself, for repetition, code in the wrong place, and names that no longer fit. Drop list entries that belong only to discarded changes.
2. Update the outdated tests, add the missing ones, update the documentation, and run the project's full checks.
3. Have all the kept changes reviewed together, as one change, by an independent reviewer with `review-code`. Many small changes can each look fine and still add up to a poor design. Ask for a review of design and repetition as well as correctness, with a broad brief, not the short one for small, low-risk changes.

Remove the list once everything in it is done, before the merge.
