# Queue: fixes from the 2026-12-29 in-depth review

Branch `maintain-skills-in-depth`. Item numbers are those of the [review record](../skills/2026-12-29-in-depth-review.md). The user approved 1 to 22, 6a, 7a, 8a, and 9a to 9c on 2026-12-29. Items 20 to 22 only change records, so the main session made them directly.

## 1. Add Superpowers to the source list

Status: integrated. Depends on: none. Started 2026-12-29 09:39, integrated 2026-12-29 09:42, 3 min since 2026-12-29 09:39. Commits `cc02ffe`.

Decision: add one row to `maintain-skills/references/sources.md`: `https://github.com/obra/superpowers`, with the directories `skills/writing-skills`, `skills/subagent-driven-development`, `skills/diagnosing-superpowers`, and `skills/systematic-debugging`, each linked like the existing rows. Say in the row that it is followed for ideas, not text. Name it beside the other two sources in the README's sentence on where maintain-skills looks for ideas. Do not add it to the README's credits or LICENSES.md, since no text is adapted from it. In `collection-state.md`, add its start revision `522986d` to "Next review".

## 4. Update the backlog as each item is integrated

Status: integrated. Depends on: none. Started 2026-12-29 09:39, integrated 2026-12-29 09:41, 2 min since 2026-12-29 09:39. Commit `3fac453`.

Decision: in `queue-work`, when an item is integrated, the main agent updates or removes the backlog items it finished or changed, as the user's rules for project knowledge say, with a fallback that does the same without such rules. Before bringing the user's branch into the main branch, it checks the backlog for other items the work made outdated. In `worktree-agent.md`, implementers leave the project's backlog to the main agent, as they do the queue file, unless the item is itself a backlog change. In `queue-work`'s "Finish the queue" step 2 and the `finish-queue.sh` usage text, replace the "closed backlog item" example with one that belongs to the queue as a whole, such as a pointer to the queue in another record.

## 5. Diagnose again when a stated cause is wrong

Status: integrated. Depends on: 4 (same file). Started with 4, integrated with 4. Commit `669d9ec`.

Decision: a queued repair records the reproduction when one exists, and whether the cause was confirmed or only stated (`queue-work`, the "For a repair" bullet). In `fix-bug`, for a queued item: without a reproduction, build one first as "Establish the failure" says. When the evidence contradicts the carried cause, do not repair that cause. Diagnose again from "Diagnose before repairing" and report the different cause. If the new repair goes beyond what was agreed, stop and report it as a question. Keep `worktree-agent.md`'s "start from it rather than repeating it" consistent with this.

## 7. Match whole source IDs in collect's history search

Status: integrated. Depends on: none. Started 2026-12-29 09:39, integrated 2026-12-29 09:42, 3 min since 2026-12-29 09:39. Commits `fe6849c`.

Decision: in `collect`, replace the `git log -S` example with `git log --all -G '1a2b3c4d/Claude-2/A1a([^0-9a-z]|$)'`. Say why: the ending keeps an ID from matching a longer one, such as `A1a1`, and `--all` covers branches not merged yet. Match IDs whole in the queue and the backlog too.

## 9. Do not pass a routing case that ran no agent

Status: integrated. Depends on: none. Started 2026-12-29 09:39, integrated 2026-12-29 09:42, 3 min since 2026-12-29 09:39. Commits `79b0b6a`, `075a54b`.

Decision: `routing-test.sh` gives a case whose project folder is missing, or whose run produced no agent output, its own verdict `error`, documented in the usage text and covered by tests, with a stub agent and no real agent run. In `routing-cases.tsv`, correct `~/projects/personal/mrzli/mrzli-jslib` to `~/projects/personal/mrzli-jslib`. Leave the `project-tooling` cases alone (item 18, not approved).

## 8. Keep a trace of items dropped from the queue

Status: integrated. Depends on: none. Started 2026-12-29 09:46, integrated 2026-12-29 09:50, 4 min since 2026-12-29 09:46. Commits `ff41f05`, `463b11c`.

Decision, approved 2026-12-29: `queue-work` gets the status "dropped". In `collect`, for a replacing item marked `dropped`: in the backlog, remove the replaced item as now. In the queue, if not yet started, set its status to dropped instead of removing it, and record beside it every source ID it replaces with the version. An item already dropped in the queue with the same decision is skipped, and the question for a changed decision stays. The text on comparing a later note with the replaced version also covers the dropped queue entry.

## 11. Report how long a review took

Status: integrated. Depends on: 8 (same file). Started and integrated with 8. Commits `e61eccf`.

Decision, approved 2026-12-29: the "Who reviewed" part of the report in `worktree-agent.md` also gives how long the review took, when the tools report it. `queue-work`'s measurements line records it with the review's findings, so it is there at the merge.

## 9a. Show error for a routing run that fails partway

Status: integrated. Depends on: 9. Started and integrated with 8. Commits `6fae76f`, `6e36c40`.

Decision, approved 2026-12-29: `routing-test.sh` also gives `error` to a run that produced agent output and then failed, such as on a rate limit: a Claude `result` record with `is_error`, or a Codex `turn.failed`. First find from the official documentation how a stop at `--max-budget-usd` reports itself. A run stopped by the budget is not a failure for this purpose, because the limit is part of the test's design, so it is judged as before. If the documentation does not separate the two, stop and report it. Cover it with stub-agent tests, and update the usage text and header.

## 13. Let quick mode win over collect

Status: integrated. Depends on: 8 (same file). Started 2026-12-29 09:52, integrated 2026-12-29 09:56, 4 min since 2026-12-29 09:52. Commits, with 12: `b0b9a64`, `0dcef6f`, `40ae027`, `4e714ea`, `791a21e`, `6c96032`.

Decision, approved 2026-12-29: while quick mode is on, `collect` has the items marked `now` made as the `quick` skill says, by the main session in the foreground, instead of through `queue-work`.

## 12. Say what quick mode does with work already running

Status: integrated. Depends on: none. Started and integrated with 13.

Decision, approved 2026-12-29, for `queue-work` items that were started before the user typed `/quick` and have not been integrated:

- Items already started keep running to the end, including their reviews. No further queued items start while the mode is on.
- Their results wait on their own branches and are integrated after the mode ends. Say so in one line when the mode starts, only if such work is running.
- The user can ask for one of them sooner. Then integrate it right away, and note its commits in the list of shortcuts as not part of the quick changes, so "keep some" and "discard" at the end leave them in place.
- This does not affect changes the user asks for in quick mode, which stay visible at once, as the skill already says. Do not add a sentence about it, since the user said it goes without saying.

Nothing applies when no such work is running. Keep "Start", "While on", "Finish a batch in the background", and "End" of `quick` consistent with this, and `queue-work` where it describes quick mode.

## 2. Date each handoff

Status: integrated. Depends on: none. Started 2026-12-29 09:57, integrated 2026-12-29 09:58, 1 min since 2026-12-29 09:57. Commit `a51dea3`.

Decision, approved 2026-12-29: in `handoff`, right after the title line, which stays first because `warmup` checks it, a handoff has a line with the date and time it was written, the commit it describes when it describes a repository's state, and a reminder to check what is already done before starting, such as "Written 2026-12-29 10:05, at commit c33c025. Check what's already done before you start." The agent reads the time from the clock.

## 3. Trial: test new wording for a rule agents ignore

Status: integrated. Depends on: none. Started and integrated with 2. Commits `7969184`, `0907379`.

Decision, approved 2026-12-29 as a trial: a short paragraph in `writing-skills`. It applies only when rewording a rule that agents were seen not to follow. Before relying on the new wording, give the same small task to about five fresh agents for each of three versions: the old wording, the new wording, and no rule. Run them side by side, in a place where they cannot change a real project. Count how many do what the rule wants. If the new wording does better, use it. If both wordings do equally badly, look for something else, such as an automatic check. If agents do fine without the rule, propose deleting it. Say that the result is a hint, not proof. Do not name the source of the idea in the skill.

Add a row to "Open trials" in `collection-state.md`, since 12-29, idea from Superpowers `writing-skills` at `522986d`. Keep if the test changes the chosen wording and later transcripts show the rule followed. Drop it if the versions do not differ in two uses.

## 10. Follow the current rule on skipping reviews

Status: integrated. Depends on: none. Started 2026-12-29 10:08, integrated 2026-12-29 10:11, 3 min since 2026-12-29 10:08. Commit `7f3a661`.

Decision, approved 2026-12-29: `queue-work` skips the review only when an item's commits only add, update, or remove work-in-progress records, such as a backlog note or a record in `.scratch/`, under the conditions in the user's rules for Git and checks. Without such rules, review them like other commits.

## 14. The user's approval counts in whichever session they gave it

Status: integrated. Depends on: 10 (same file). Started and integrated with 10. Commits `f70ea4a`, `3c6eeb3`.

Decision, approved 2026-12-29, for an effort run with `coordinate`:

- What the user approved in one session counts in the others. When the hub sends a participant work or a decision and says the user approved it, the participant acts on it without asking again. This covers only what the user approved.
- The exception is merging into the main branch and pushing. The session that does them asks the user once in its own window, and one yes covers the whole effort, as "Permissions" already describes.
- Steps that the user's rules ask to confirm because they destroy something keep their confirmation.
- `coordinate`: change the rule "Approvals stay in each participant's window", the starting message's list, and "Permissions" to match. The hub says what the user approved, and never presents its own suggestion as approved.
- `queue-work`: work a hub sends this way counts as agreed and may start a batch, by a short reference to `coordinate`.

Keep it short and prefer replacing text over adding it. The user does not want points added only because they were discussed. Update the open trial row for `coordinate` in `collection-state.md` where its signals contradict this, such as "a participant treats a hub message as approval for an action outside the user's answer".

## 6. Drop "migration" from implement

Status: integrated. Depends on: none. Started 2026-12-29 10:17, integrated 2026-12-29 10:24, 7 min since 2026-12-29 10:17. Commit `bd90f67`.

Decision, approved 2026-12-29: in `implement`, "Include documentation, configuration, and migration changes needed to make the requested behavior usable" becomes "Include documentation and configuration changes needed to make the requested behavior usable". Add nothing.

## 16. Count main sessions and background agents separately

Status: integrated. Depends on: none. Started and integrated with 6. Commits `19a572c`, `eeea50f`.

Decision, approved 2026-12-29: `skill-usage.sh` reports the user's main sessions and background agents (subagents) in separate columns, instead of counting each subagent's log as a session. Update its header comment and usage text, the `maintain-skills` sentence that describes it, and the method note in `collection-state.md`. Cover it with tests. Tell the two apart by where Claude Code keeps the logs or by their fields, and name what is undocumented in the header, as the script already does for the log layout. Codex logs keep their current treatment unless they show the same split.

## 18. Correct the old project name in the routing cases

Status: integrated. Depends on: none. Started and integrated with 6. Commits `374d472`.

Decision, approved 2026-12-29: in `routing-cases.tsv`, `project-tooling` becomes `project-template` in the three cases that name it. Change nothing else in them.

## 15. Name Yield for waiting on an agent

Status: integrated. Depends on: 16 (same record). Started 2026-12-29 10:24, integrated 2026-12-29 10:26, 2 min since 2026-12-29 10:24. Commit `c290c8e`.

Decision, approved 2026-12-29: in `worktree-agent.md`, a helper waits for an agent it started, such as its reviewer, with a tool that pauses until background work reports, such as Claude Code's `Yield`. Ending the turn without a report stays as the fallback for tools without one. Update the matching trial row in `collection-state.md`, whose counts measure the older way. Its evidence: `Yield` first appears in helper transcripts on 12-21, and 53 of 55 helpers used it on 12-22.

## 16a. Make skill-usage's "read" exclude sessions that also invoked the skill

Status: integrated. Depends on: 16. Started and integrated with 15. Commit `7a22aaf`.

Decision, a bug fix that brings the script in line with its own usage text, which says "without invoking it": a session or background agent that both invoked and read a skill counts only as invoked, in both pairs of columns. Test first.

## 17. Name the writing skills in AGENTS.md

Status: integrated. Depends on: none. Started and integrated with 15. Commit `f281e01`.

Decision, approved 2026-12-29: in this repository's `AGENTS.md`, the steps for a skill change start with "Write the change with the `writing-skills` and `writing-text` skills", linked like the others. Reword the lead-in, which now says "After every skill change", so it fits a step that comes first.

## 19. Ignore the folder the script tests create

Status: integrated. Depends on: none. Started and integrated with 15. Commit `4a14a8c`.

Decision, approved 2026-12-29: add `__pycache__/` to this repository's `.gitignore`.

## 6a. Check that a rule is useful beyond one project

Status: integrated. Depends on: none. Started 2026-12-29 10:38, integrated 2026-12-29 10:38, 0 min since 2026-12-29 10:38. Commits `6ebdfdd`, `568f609`.

Decision, approved 2026-12-29: in `writing-skills`, add this bullet to the list under "Check where each rule belongs": "When a rule would help only one project, make it more general, or propose it for that project instead. A skill for one kind of work, such as backend, is fine, and examples can be specific."

## 7a. Correct the sentence on items found only in history

Status: integrated. Depends on: none. Started 2026-12-29 10:51, integrated 2026-12-29 10:57, 6 min since 2026-12-29 10:51. Commit `87ddfeb`.

Decision, approved 2026-12-29: `collect` says "An item found only in history was integrated or dropped". Since the search covers all branches, the item may also still be open on another branch. Correct the sentence, and any rule after it that relies on the old meaning. An item with the same decision that is open on another branch is still skipped, because it is handled there.

## 8a. Ask about an item a fork dropped and then brought back

Status: integrated. Depends on: 7a (same text). Started and integrated with 7a. Commits `3421b5e`, `4a924e3`, `17da2cd`, `5c8a75c`.

Decision, approved 2026-12-29: when a fork dropped an item and its later note holds the item again with the same decision, `collect` asks in one line instead of skipping it silently. Ask only when the fork itself dropped the item and then brought it back. An item dropped another way, such as by the user in the main session, is still skipped when the fork's note merely repeats it, so the user is not asked again at every yield. If the skill's records cannot tell these two apart, report it instead of adding a new record.

## 9b. Keep relying on Codex's undocumented error items

Status: integrated. Depends on: none. Started and integrated with 7a. No commit, an existing test covers it.

Decision, approved 2026-12-29: `routing-test.sh` may rely on Codex reporting warnings as items of type `error`, which Codex does not document. The script's header already names it. Make sure a test covers it, and change nothing else.

## 9c. Show error for a Claude run that ends without a result

Status: integrated. Depends on: 9b (same script). Started and integrated with 7a. Commits `ad0d9c1`, `8215da8`.

Decision, approved 2026-12-29: in `routing-test.sh`, a Claude run whose output has no `result` record, such as after a crash, gets the verdict `error`. A stop at the budget is still judged as usual. Test first, and update the header and the usage text where they describe failed runs.

## Models

Both agents run on the middle tier (Sonnet): 4 and 5 need judgment across several files, and 9 needs judgment on what counts as no output. Items 7, 9, and 1 go to one agent in that order. Reviews run on Opus. Items 8, 11, and 9a go to one Sonnet agent in that order, since 8 and 11 share files and 9a needs judgment. Items 13 and 12 go to one Sonnet agent, since 12 must fit several sections of `quick`. Items 2 and 3 go to one Sonnet agent, since 3 needs careful wording. Items 10 and 14 go to one Sonnet agent, since 14 spans two skills. Items 6, 18, and 16 go to one Sonnet agent, since 16 needs judgment on the log layout. Items 15, 16a, 17, and 19 go to one Sonnet agent, since 15 needs careful wording. Item 6a goes to a fork, since it is one line. Items 7a, 8a, 9b, and 9c go to one Sonnet agent, since 8a needs judgment on what the records can tell.

## Measurements

- 4 and 5: Sonnet, 116,498 tokens, 143 s. No restarts, stalls, or takeovers. First check run passed. Review on Opus 5.6, about 46 s: 0 blocking, 0 major, 3 minor, 2 nits, 1 fix round.
- 7, 9, and 1: Sonnet, 124,948 tokens, 207 s. No restarts, stalls, or takeovers. First check run passed. Review on Opus 5.6, about 70 s: 0 blocking, 0 major, 2 minor (left open as questions), 1 nit, 1 fix round.
- 8, 11, and 9a: Sonnet, 147,368 tokens, 195 s. No restarts, stalls, or takeovers. First check run passed. Review on Opus 5.6, about 58 s: 0 blocking, 0 major, 3 minor, 2 nits, 1 fix round. One minor finding left open as a question.
- 13 and 12: Sonnet, 110,741 tokens, 168 s. No restarts, stalls, or takeovers. First check run passed. First review on Opus, about 47 s: 0 blocking, 1 major, 4 minor, 0 nits. The major finding was fixed on Sonnet. Second review on Opus 5.6, 51 s: 0 blocking, 0 major, 2 minor, fixed as suggested. 3 fix rounds, no escalation.
- 2 and 3: Sonnet. No restarts, stalls, or takeovers. First check run passed. Review on Opus 5.6, about 23 s: 0 blocking, 0 major, 0 minor, 1 nit, 1 fix round.
- 10 and 14: Sonnet, 111,647 tokens, 188 s. No restarts, stalls, or takeovers. First check run passed. Review on Opus 5.6, about 42 s: 0 blocking, 0 major, 2 minor, 2 nits. Review of the fixes, under 15 s: no findings. 1 fix round, one nit left open.
- 6, 18, and 16: Sonnet. No restarts, stalls, or takeovers. First check run passed. Review on Opus, about 83 s: 0 blocking, 0 major, 0 minor, 1 nit, 1 fix round.
- 15, 16a, 17, and 19: Sonnet. No restarts, stalls, or takeovers. First check run passed. Review on Opus, about 22 s: no findings.
- 6a: fork on Opus 5.6. No restarts, stalls, or takeovers. First check run passed. Review on Opus, about 8 s: 0 blocking, 0 major, 0 minor, 1 nit, fixed as suggested by the main session.
- 7a, 8a, 9b, and 9c: Sonnet. No restarts, stalls, or takeovers. First check run passed. Review on Opus 5.6, about 49 s: 0 blocking, 1 major (8a), 1 minor, 1 nit. The implementer fixed the major finding on Sonnet, and the Opus review of that fix, about 39 s, found nothing blocking or major, 2 minor, 1 nit. The main session fixed one minor and the nit, and the Opus review of that, about 23 s, found 1 older minor and 1 nit, both fixed as suggested.
