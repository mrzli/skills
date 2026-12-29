# In-depth review, 2026-12-29

An in-depth `maintain-skills` review: a text review of the skills, the README, and the global rules by four fresh Opus reviewers split by area, and a source search by a fifth fresh agent. Skills at master `ab18d7a`, global rules at archon `7bf84b1`. Everything below is a recommendation until its line in "Decisions" says otherwise.

## Decisions

- 1, 4, 5, 7, and 9: approved by the user on 2026-12-29 and applied.
- 8, 11, and an addition to 9 (a run that fails partway also gets `error`): approved by the user on 2026-12-29 and applied.
- Raised by the fixes and approved by the user on 2026-12-29, as recommended, and applied: the `collect` sentence on items found only in history, now that the search covers all branches (7). A fork that revives an item it dropped, which `collect` may skip (8). Relying on Codex's undocumented `error` item type in `routing-test.sh`, and giving `error` to a Claude run with no `result` record (9).
- 12 and 13: approved by the user on 2026-12-29, as recommended, and applied. For 12, the user can also ask for running work to be brought in sooner, and changes asked for in quick mode stay visible at once.
- 2, and 3 as a trial: approved by the user on 2026-12-29 and applied.
- 10: approved by the user on 2026-12-29 and applied.
- 14, applied: the user said on 2026-12-29 that their approval counts whichever session they gave it in. The exception is merging and pushing, which the session doing them asks about once in its own window.
- 6, 16, and 18: approved by the user on 2026-12-29 and applied. For 6, only the word "migration" is dropped and nothing is added.
- 15, 17, and 19: approved by the user on 2026-12-29 and applied.
- Raised while discussing 6: a check in `writing-skills` that a rule is useful beyond one project. Approved by the user on 2026-12-29 and applied.
- 20, 21, and 22: approved by the user on 2026-12-29 and applied.

## Sources

- Matt Pocock's skills: `4ae2317` to `558baad`, 75 commits, 45 in the listed directories. Read the in-scope diff except the `setup-matt-pocock-skills` files and the wizard script. Keep.
- pstack: `ae5650f` to `572c116`, 10 commits. Read the main new or rewritten skills, not `statechart`, `why`, the guide pages, or most principle skills. Keep, on watch: this is the second review that adopts nothing from it. Propose removal if the next one also finds nothing.
- Rejected as new sources: TheQtCompanyRnD/agent-skills `6b14b70` (no evidence of its authors' own use, reconsider if QML work resumes), EveryInc/compound-engineering-plugin `dc1dcad` (built around pull requests, mostly overlaps), joshp123/jjpstack, steipete/agent-scripts, getsentry/skills, gamedev-skills/awesome-gamedev-agent-skills, addyosmani/agent-skills, mitsuhiko/agent-stuff, Dimillian/Skills, and trailofbits/skills.

## Items

From the source search:

1. **Add `obra/superpowers` to the source list**, revision `522986d`, MIT, with `skills/writing-skills`, `skills/subagent-driven-development`, `skills/diagnosing-superpowers`, and `skills/systematic-debugging`. It is maintained, covers background implementers, session diagnosis, debugging, and skill writing, and cites failures from real sessions. The evidence of the author's own use is indirect. Follow it for ideas, since its tone is absolute and it requires test-driven development, which the user declined.
2. **`handoff`: start with the date, and the commit it describes when there is one, and tell the reader to check branches, commits, and "not done yet" claims first.** From Matt Pocock `4536c43`. The search agent found about seven handoffs since 2026-11-10 that were outdated or already done when received. Keep if receiving agents check state first. Revert if they still act on outdated claims.
3. **`writing-skills`, trial: before rewriting a rule agents ignored, run the old wording, the new wording, and no rule in about five fresh sessions each.** From superpowers `writing-skills`. Evidence: "Write nothing to the user" in `spawn` and `yield` was not followed. Costs about 15 short runs per rule. Drop it if the variants do not differ in two uses.

From the text review, medium:

4. **`queue-work` closes backlog items only when the queue ends** (`queue-work:179`, `finish-queue.sh` usage). The global rules want the backlog updated with the work. Update it when each item is integrated, by the main agent only, and check it for outdated items before the merge.
5. **`queue-work` and `fix-bug` do not say what to do when a stated cause is wrong or has no reproduction** (`queue-work:24`, `fix-bug:6`). Record whether the cause was confirmed or only stated, build a reproduction first, and diagnose again when the evidence contradicts it.
6. **`implement` asks for migration changes without the condition on saved data** (`implement:41`). Limit it to where a compatible form is kept, and add "ask first when real saved data would become unreadable" to the fallback at `:32`.
7. **`collect`'s history search matches longer IDs and misses other branches** (`collect:37`). `git log -S` for A1 also finds A10. Use `git log --all -G '<ID>([^0-9a-z]|$)'`, and match IDs whole in the queue and backlog.
8. **An item dropped from the queue before it is committed leaves no trace** (`collect:70`, `queue-work:28`), so a later note can queue it again. Add a "dropped" status and keep the entry with its source IDs.
9. **A routing case with a missing folder passes** (`routing-cases.tsv:95`, `routing-test.sh`). Correct the path, and give a missing folder or an empty run its own verdict, with a test.
10. **`queue-work` skips reviews by an older version of the global rule** (`queue-work:123`). Refer to work-in-progress records under the rule's conditions.
11. **Helpers do not report how long a review took** (`worktree-agent.md`, `queue-work:34`), which the global rules require at the merge.

From the text review, low:

12. **`quick` does not say what happens to a queue already running.** Recommended: let started items finish, start no more, and integrate them only after the mode ends. Alternative: keep integrating them and leave them out of what "End" can discard.
13. **`collect` during quick mode has two conflicting routes.** Recommended: make the `now` items as `quick` says.
14. **`queue-work` does not say that work a hub sends may be queued** without the user's confirmation, as `coordinate` says.
15. **`worktree-agent.md` predates Claude Code's `Yield`** for waiting on a reviewer. Name it first, with ending the turn as the fallback, and update the trial row.
16. **`skill-usage.sh` counts each subagent as a session.** Report main sessions and subagents separately, with a test.
17. **`AGENTS.md` does not name `writing-skills` and `writing-text`**, which the push check requires. Add them as the first step.
18. **Three routing cases name `project-tooling`**, which is now `project-template`.
19. **`.gitignore` lacks `__pycache__/`**, which the script tests create.
20. **Backlog 4 (model tiers for other skills) looks settled** by the global rule on choosing models and by queuing. Recommended: remove it.
21. **Backlog 1 to 3 hold stale status:** an answered check under 1, and 2 says "requested once" while 3 says it recurs. Drop the check, and decide 2 together with 3.
22. **`quick` has no trial row in the collection state.** Keep if the cleanup in "End" runs before changes reach the main branch. Revise if changes reach it without that cleanup, the shortcut list is lost, or batches often conflict.

No change to the global rules is needed.

## Rejected ideas

- Batching a reviewer's reads, or a prepared diff file: very large reviews are already rarer, and sampled reviews batch their reads.
- Auditing all skill text by ablation (pstack `no-prose`): too costly. Item 3 is the small version.
- `reframe` (pstack), citing only opened URLs, and mock drift (Matt Pocock): no observed need.
- Stopping after repeated failed fixes: no clear case found.
- `ea` wiki, qualified nouns, and "the brief is the whole bar": covered locally.

## Data for the review-sizing trial

Review agents counted by their descriptions, so approximate. The first row is the baseline.

| Period | Reviews | Median tokens | Mean tokens | Share in reviews over 5M |
| --- | --- | --- | --- | --- |
| 11-25 to 12-03 | 471 | 599K | 1.41M | 31% |
| 12-04 to 12-14 | 347 | 834K | 1.40M | 26% |
| 12-15 to 12-29 | 428 | 701K | 1.18M | 9% |

## Gaps

Codex behavior, live `spawn`, `yield`, `collect`, and `coordinate`, and a real `create` run were not tested. Transcript searches used keywords. The open trials were not evaluated, because an in-depth review does not cover usage.
