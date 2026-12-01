# Text review of the skills and the global rules, 2026-12-01

This is an in-depth `maintain-skills` review. Four fresh Opus reviewers read all of the skill text, the README, this repository's `AGENTS.md`, `LICENSES.md`, and `.codex/config.toml`, the scripts, the routing cases, and the user's global rules (archon `data/home/.codex/AGENTS.md`, identical to the deployed copy). They split the work by area:

- Cross-session skills: `collect`, `spawn`, `yield`, `handoff`, `warmup`, and the shared scripts.
- The other conversation skills, the docs skills, `teach`, and the global rules.
- Delivery, investigation, and planning, with their hand-offs to `queue-work`.
- Workflow, the repository docs, and the routing cases.

Each reviewer had the 2026-11-24 text review, the declined list, the open trials, and the global-rule changes since archon `7e18c57`. The main session checked the high-severity findings against the files. Line numbers are as of master `c886153`.

All areas were clean on the following: invocation settings agree across all 29 skills, every `name:` matches its folder, links and symlinks resolve (the `{URL}` placeholder in `teach/RESOURCES-FORMAT.md` is intended), the README catalog lists all 29 skills, script usage in the text matches the scripts, `measurement.md` in `fix-bug` and `optimize` is a symlink to the shared copy, and items from the 2026-11-24 review checked by the reviewers are still applied.

Items marked [archon] change the global rules and go to archon as a handoff. Each item gives the main session's recommendation.

## Decisions

Status: all items decided and applied on branch `text-review-2026-12-01` on 2026-12-01. Items 6 (its rule), 16, 46, 47, and 48 went to archon in one handoff, which the user applied (archon `3773fe2` to `3d6612f`); the last memory note was then deleted. Decisions: item 7 decided as recommended (optimize queues its attempt loop in the main session). The user approved the remaining recommendations without reading them, except items 1, 6, 13, 16, 45, and 46 to 48, which are still to be asked. Items 11, 17, 26, and 39 were held back for a check by the user, who then approved all four as recommended (item 39: restate only the changed part, and only after a correction that could be read more than one way). Item 26 extended at review: a cause the user states as fact counts as known (routed to queue-work, tiered like a contained item); a cause stated as a guess goes to fix-bug for diagnosis. Item 1 decided as recommended (an item's decision comes only from the note of the fork named in its source ID). Item 6: the user deleted the three memory notes that repeated or contradicted the global rules; the fourth (run cheap required steps without asking) goes to archon as a handoff, and its memory note is deleted once archon has the rule. Item 13 decided as recommended (one confirmation line). Archon items: 16 approved with the line drawn by who reads the text (instructions agents follow are not documentation); 46 approved; 47 changed to: a backlog note or other work-in-progress record needs no review, except when it records a decision as made or removes or rewrites items the user did not ask to change; 48 approved as: the delegating agent chooses the skill and names it in the brief, unless the skill being followed says how its helpers choose. All five archon items, with item 6's rule, are in one handoff. Item 45 decided as recommended (yield refuses in a fork's tab when the session is not the fork). Item 49 decided as recommended (recorded source IDs carry the tree's ID).

## High

1. **A parent fork's stale copy of a child's item can overwrite the child's newer decision** (`yield:20`, `collect:33-41`, `:57`). `collect` reads notes at any depth, and `yield:20` also has each fork carry its children's items with their source IDs. If a child yields a changed decision after its parent last collected, the parent's next yield still carries the old one, and the main session applies it as a "changed decision". `collect:41` guards only the withdrawn case. `yield:20` also carries less than `collect:57` asks (no durable decisions). Recommend: take an item's decision only from the note of the fork named in its source ID; a fork that changes a child's item gives it its own source ID and names the ID it replaces; make `yield:20` carry what `collect:57` lists. Alternative: drop carrying children's items, losing a parent's ability to revise them.
2. **A queued investigation or performance item has nowhere to report its result** (`worktree-agent.md:39-47`, `queue-work:87`, `:71`). The worktree report allows only commits, checks, review, choices, and questions, "and nothing else", and leaves out file paths, but `investigate` and `optimize` items produce an answer, a record path, or metric values. `queue-work:71` also reviews `.scratch/`-only commits, which the global rules exempt. Recommend: add "the item's result, when its skill produces one" to the report, lead the item report with it, and skip review for `.scratch/`-only commits as the user's rules for Git and checks say.
3. **`fix-bug` and `refactor` queue even when the user asked for the work here and now** (`fix-bug:26`, `refactor:22`, `implement:12`). Their main-session bullets have no exception, against the agreed rule. `implement:12` also omits `queue-work`'s foreground fallback. Recommend: add "unless the user named `implement` or asked for the work here and now; then use `implement`", and restate the cases in `implement:12`.
4. **"Shared unit" asks about helpers the global rules say to make and list** (`implement:28`, `refactor:22`, `:25`, `optimize:22`, `review-code:24`). The global rules now define a unit as any code with an interface, and say a helper inside an existing module is not structure; only a new shared module is. Recommend: replace "a shared unit that does not exist yet" with "a shared module that does not exist yet", or drop it since "module" is listed.
5. **`recap` lists items the user left undecided and questions already settled** (`recap:25`, through `:36`, `:40`). The new Approval rule keeps undecided items in the backlog, out of lists of what waits on the user, and says not to ask what is settled. Recommend: leave both out, as the user's rules for approval say.
6. **This project's private memory contradicts the global rules** (`~/.claude/projects/-home-mrzli-projects-personal-mrzli-skills/memory/`). `branch-per-group-workflow.md` says not to merge without "merge" and to keep branches, against the small-documentation exception and `git branch -d` after merging. `home-directory-changes.md` says to give the user instructions, against handoffs to archon. `us-english.md` duplicates the Writing rule. The global rules now say lasting preferences belong in them, not in private memory. Recommend: delete those three; move the gist of `run-required-steps-without-asking.md` into the global rules [archon] or keep it, then delete it. The user decides.

## Medium

7. **`optimize` has no main-session split** (`optimize`, `queue-work:3`, `:7`, README:30, `guide:38`, `routing-cases.tsv`). It runs every keep-or-revert attempt in the foreground, so the user waits, against the default-queue decision, which covered only `fix-bug` and `refactor`. `queue-work` already records a performance item's metric, workload, and stop condition. Recommend: in the main session, `optimize` settles the metric, workload, stop condition, and frozen command, then queues the attempt loop as one item; its description gains "already agreed … belongs to queue-work"; update `queue-work:7`, README, `guide`, and add a routing case (`queue-work,!optimize` for agreed performance work). Lesser option: document `optimize` as a foreground exception.
8. **After queuing, the main session reads steps meant for the implementer** (`fix-bug:29-31`, `refactor:27-33`). Recommend: say at the hand-off that in the main session the skill ends after queuing and reporting, and the rest applies to the agent that runs the work.
9. **The cause and the preservation evidence fall between `fix-bug`/`refactor` and `queue-work`** (`fix-bug:35`, `refactor:33`, `queue-work:87`). Recommend: `fix-bug` gives the cause and evidence when it queues; `queue-work`'s item report adds that the reproduction passes for repairs, and the preservation evidence and what became simpler for refactorings.
10. **`optimize` reports only baseline and final values** (`optimize:41`). The new Writing rule asks for the baseline and the result after each step. Recommend: report the value after each kept change, as the user's rules for writing say, with that as the fallback.
11. **`fix-bug`'s description overlaps `queue-work` for a fix with a known cause** (`fix-bug:3`). Recommend: "A fix whose cause is already known, or one already agreed in an ongoing discussion, belongs to queue-work."
12. **`warmup` reports handoffs already applied** (`warmup:13`). `/tmp` holds five `handoff-skills-from-*` files, at least four applied. Recommend: report only handoffs whose change the repository's commits or records since the file's date do not contain, and only the highest-numbered revision.
13. **`spawn` and `yield` say "Write nothing to the user", which agents do not follow and which conflicts with the new skill-choice line** (`spawn:39`, `yield:26`). Transcripts show agents confirm anyway. Recommend: allow one short line, such as "Opened Claude-1: F2 zoom cap". Alternative [archon]: the global rule exempts skills the user invoked by name.
14. **`collect` searches history only in the queue folder** (`collect:33`). A backlog item done or dropped later comes back on the next yield. Recommend: search all history for the source ID, treat a match found only in history as integrated or dropped, and ask in one line when unclear.
15. **`glossary`'s "the next item" points to the wrong bullet** (`glossary:33`). Recommend: "as the general-word rule below allows".
16. **"Documentation-only" is unclear in a repository whose code is Markdown** [archon] (global Git rule on small documentation-only changes). A skill edit could be merged unasked. Recommend: say agent instructions and skills are not documentation for this rule, or name what qualifies.
17. **`teach` has no stopping point** (`teach`). Recommend: each session produces one lesson or reference, opens it, answers follow-ups, and stops; bound "until it is well populated" (`:76`).
18. **`interrogate`'s question template puts the internal title before the plain framing** (`interrogate:12-22`). Recommend: the body placeholder becomes "what changes for the user, then the options, as the user's rules for writing say".

## Low

19. **`queue-work` never says to stop an integrated or replaced implementer** (`queue-work:83`, `:65`, `:79`). New global rule. Recommend: add it with a fallback.
20. **`refactor:25` repeats `implement`'s fallbacks** (`writing-skills:14`). Recommend: drop the lasting-structure sentence; keep the rename sentence only for the `glossary` update.
21. **`queue-work:74` assumes every foreground item went through `implement`**. Recommend: "already reviewed through the skill it used".
22. **`queue-work:19`'s refactoring fields omit the characterization coverage to write first** (`refactor:14`). Recommend: add it.
23. **A trial criterion contradicts the full-parallelism rule** (`collection-state.md`, trial "up to 8 ready items"). Recommend: revise only on builds that time out or fail under load, or the user often lowering N.
24. **Routing case 64 guards the wrong skill** (`handoff,!implement`). Recommend: `handoff,!implement,!queue-work`.
25. **`maintain-skills:65` says cases never name a skill, but case 45 does on purpose**. Recommend: "except cases that check that naming a skill loads it".
26. **Model tier for a repair whose cause is already diagnosed is unclear** (`queue-work:44`, `:46`). Recommend: a repair with its cause diagnosed and no design question open is tiered like other contained items.
27. **`guide` wording predates the main-session split** (`guide:38`, `:47`). Recommend: "in the main session" at `:38`; "can go straight to `queue-work`" at `:47`.
28. **`queue-work:7` holds about ten rules and repeats the description** (`writing-text`). Recommend: keep the purpose sentence, make the routing exceptions a short list.
29. **`routing-test.sh -h` exits 2**, unlike `skill-usage.sh` and `finish-queue.sh`. Recommend: exit 0 for `-h`/`--help`, run `scripts/tests`.
30. **Backlog 1's check on `design` is still open** (`.scratch/backlog.md:8`). `queue-work:46` names no skill for settling design. Recommend: name `design` there.
31. **Finished text reviews kept only as history** (the 2026-11-02 and 2026-11-09 text reviews). Recommend: drop the history pointers and remove both files.
32. **`recap:36`, `:46` repeat the few-words ID rule after referring to it**. Recommend: drop the repetition.
33. **`clarify:7` re-explains the last response when loaded implicitly for "what is X" with no argument**. Recommend: explain what the argument or request names, else the last response.
34. **`teach`'s glossary format is unclear about who writes entries** (`GLOSSARY-FORMAT.md:3`, `:35`). Recommend: the agent records the user's own definition, corrected as needed.
35. **Bold lead-ins that only restate the sentence in `teach`'s format files** (`tells.md:29`). Recommend: merge them.
36. **Wrong purpose in `MISSION-FORMAT.md:26`**. Recommend: "keeping lessons focused on the mission".
37. **`tells.md:20`'s colon rule would flag label lists**. Recommend: allow a colon after a label in a definition list.
38. **`writing-skills:23` and `:27` read as contradicting on paths outside the category folder**. Recommend: "a path in the skill's text" at `:27`, move `:32` next to `:23`.
39. **`restate:14` may act after a correction the user never confirmed**. Recommend: restate the changed part and wait again unless the correction is unambiguous.
40. **`interrogate:28` "Put every decision to the user"** beside the settled-question rule. Recommend: "every unsettled decision".
41. **"Target" means machine and repository in `handoff`** (`:11`, `:14`). Recommend: rename the argument part to **Machine**.
42. **"First message" means two things in `spawn`** (`:17`, `:33`, `agent-joins.sh:189`). Recommend: "the fork's prompt" and "its first reply".
43. **`collect:18`'s example gives an ID without a description**. Recommend: `Claude-2 (FF1: stock exclusions)`.
44. **Three small gaps in `warmup`**: no fallback for the ID rule (`:25`), "temporary directory" vs `handoff`'s `$TMPDIR`/`/tmp` (`:13`), and retrospectives only from `.scratch/workflow` (`:27`). Recommend: fix all three.
45. **A later session in a fork's tab inherits the fork's identity** (`agent-joins.sh:95-98`, `:193`, `:201`). Its `/yield` would replace the fork's note. Recommend: when `AGENT_FORK_NAME` is set and the recorded session differs, refuse or ask, with a test.

## Raised during the fixes

49. **Backlog items carry no fork-tree ID** (`collect:33-43`). After a prune, a new tree's fork can reuse an old name, so an older backlog item with the same source ID can match. `collect` now limits its history search to the tree's start and tells agents to check the item's date before skipping or updating it. Recommend later: store the tree ID with each backlog item's source ID, as handoff file names do. A design question for the user.

## Global rules [archon]

46. **The model-choice rule does not cover investigators or other non-implementing helpers** (Delegating work). Recommend: cheapest capable for lookups, most capable for an investigation whose answer decides a design.
47. **A `.scratch/` note under the documentation exception: review or not?** (Git and checks: the small-documentation exception against the `.scratch/` review exemption). Recommend: "or right away when it needs no review".
48. **The skill check for delegated work is ambiguous** (first paragraph). Recommend: "When you delegate work, choose its skill the same way and name it in the brief."
