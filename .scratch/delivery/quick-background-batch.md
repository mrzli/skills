# Finish a batch of quick changes in the background

From a handoff the user passed in on 2026-12-24, written in the nereus repository, where the user asked for the change.

## 1. Let `quick` finish a batch in the background

Status: done

Started: 2026-12-24 13:40

Decision:

- Asking to make the changes ready for the main branch has two forms, told apart by the user's words, without a fixed phrase. When they go on working, the batch so far is finished in the background and the mode stays on. When they are done, the mode ends as now. When their words leave it open, do not ask: use the background form, and say in one line that they can go on with quick changes meanwhile.
- The question of which changes to keep still applies when the user has not said it. "Finish this batch" means all of them. When some are discarded, remove them in the main checkout first, after confirming, so the batch ends at a commit that holds only what is kept.
- The user's quick work stays in the main checkout on its branch. They never open the worktree or another address.
- One background agent does the "End" steps in its own worktree, on a new branch from the commit where the batch ends. It is briefed as `queue-work` briefs an implementer, on the most capable model, because the cleanup needs design judgment. The independent review of the whole batch stays as "End" describes.
- In the main checkout, start the list of shortcuts over in a commit of its own, with the end of the batch as the new start commit. Also record the batch's branch there until it is merged, so a later session finds it. The agent works through the old list in the worktree and removes it there.
- Merging and pushing still wait for the user's word.
- After the merge, rebase only the commits after the end of the batch onto the main branch, such as with `git rebase --onto <main> <end of batch>`. On the list file, keep the newer list. Then run the quick checks again, and set the start commit in the list to the new one. The user's rules for Git cover other conflicts and pushed commits.
- Tell the user in one line that new quick changes to the code being cleaned up make the later rebase harder, and that the full checks can slow the machine down.
- One batch at a time: finish and merge a batch before starting the next one. The same holds when the mode ends while a batch is still open.
- "While on" gets an exception to its rule against background agents.
- Keep the addition short. The description and invocation settings do not change.

Footprint: `skills/engineering/delivery/quick/SKILL.md`. No routing case, since only `/quick` starts the skill and its description does not change.

Depends on: nothing.

Model: a fork, on the session's model (Opus 5.6), for a short addition to one skill with its design settled above. Review on Opus.

Commits: 102d52d, 2ba3c29, bfb67dc.

Integrated: 2026-12-24 13:43, 3 min since 2026-12-24 13:40. Implementer's run time: 48 s over two runs.

Measurements: a fork on Opus 5.6, about 97k tokens with the inherited context, no restarts. Opus reviews: first 0 blocking, 2 major (ending the mode with an open batch merged it before asking, and the agent's brief lacked the skill's path and the purpose of each change), 4 minor, 2 nits. Both major findings were fixed on Opus 5.6, and the review of that fix found nothing blocking or major, 5 minor, 1 nit, applied exactly as suggested. 2 fix rounds. The review tested the merge, rebase, and cleanup commands in throwaway repositories. No automated checks apply to skill text.
