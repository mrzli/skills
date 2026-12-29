---
name: queue-work
description: Implement work in background agents while the user keeps discussing, in dependency order. Use by default for every implementation request from the user in the main session, including a single change, a one-off request, a passed-in handoff, a small change, a bug fix whose cause the user or the report states as fact, a change the user waits on, several items, a whole backlog, and agreed items of any kind in an ongoing discussion, such as a bug fix, a refactoring, or performance work. Not for a direct request to fix a reported failure whose cause is unknown or only guessed, restructure code, or improve performance, which starts in fix-bug, refactor, or optimize, and not when the user names implement or asks for the work to be done here and now. Only the user starts quick mode, by typing /quick. While it is on, implementation requests belong to quick, unless the user names queue-work.
argument-hint: "[N]"
---

Implement the user's requested work in background agents, so the user does not wait for it and can keep deciding the next work items, however small or urgent the work seems. The exceptions:

- A direct request to fix a reported failure whose cause is unknown or only guessed, restructure code, or improve performance starts in `fix-bug`, `refactor`, or `optimize`. In the main session, each works out its diagnosis, plan, or target in the foreground, then hands its repair, execution, or attempts back here as one item.
- When the user names `implement` or asks for the work to be done here and now, in the main session, the work runs in the foreground. Waiting or urgency alone is not such a request.
- While quick mode is on, implementation requests belong to `quick`, unless the user names `queue-work`. Items started before the mode follow "Work already queued" in `quick`. When the user asks for quick mode in plain words, do not start it, and do not queue the change they asked for with it unless they say so. Tell them to type `/quick` (`$quick` in Codex).

Agreed or queued bug fixes, refactorings, and performance items stay here, and their implementers choose the skill per item, as [worktree-agent.md](worktree-agent.md) says. The user decides what is agreed and when a batch starts. Discussion can run ahead of implementation.

Run up to N ready items at once, or 8 when N is not given. The user can change N during the session.

## Keep a queue

Keep the queue in a temporary plan file that follows the project's conventions for plans, or in `.scratch/delivery/<slug>.md` if the project has none. If that location is ignored by Git, choose a tracked one, since the final state is committed. For each item, record:

- Its number in the queue, as the user's rules for IDs say for plans. Without such rules, number items in the order they are added.
- The agreed decision, with exact names, values, and choices, so an implementer can act without the conversation. It includes:
  - For a performance item, the metric, workload, stop condition, and frozen measurement command.
  - For a repair, from `fix-bug` or from a bug whose cause the user or the report states as fact, the cause, whether it was confirmed or only stated or suspected, the expected behavior, the reproduction when one exists, and the constraints.
  - For a refactoring from `refactor`, the observable contracts, preservation constraints, baseline checks, and the characterization coverage to write first.
- Its footprint: the files and areas it is expected to touch, estimated from the decision and a search of the whole repository, including docs and comments, for the names and forms it changes.
- The earlier items it depends on.
- Its status: agreed, in progress, integrated, blocked, or dropped. An item dropped before it started keeps its entry, so a later note taken in with `collect` finds its source ID.
- Its commits, once integrated.
- Its times, on one line: when it started, when it was integrated, and the time between them. Record the implementer's run time and the integration's time separately when the tools report them, such as an agent's reported run time. These measured times are what later estimates of the remaining items are based on.
- Its measurements, on one line. Across many items, these show which tier holds up for which kind of work. The review's findings alone miss most of a cheaper model's failures. The line holds:
  - The implementer's model.
  - Its restarts, stalls, and takeovers by a more capable model before the review.
  - The findings of its review by severity (blocking, major, minor, nit), how many fix rounds they took, whether a fix escalated to the most capable model, and how long the review took, when the tools report it.
  - Whether the implementer's first run of the required checks passed.
  - The implementer's cost or tokens, when the tools report them.
- Its source ID, when it came from a fork's note through `collect`, in the full form `collect` records, such as `1a2b3c4d/Claude-1/A1a`.

Read each time recorded in the queue, the start and integration times and the minutes between them, from the clock at that moment, with [queue-time.sh](scripts/queue-time.sh) or `date`. Never estimate a time or write one from memory, even when it looks close to the last one recorded.

Make an item depend on an earlier item that is not yet integrated when it builds on that item's result, when their footprints overlap, or when either changes something many files rely on, such as a specification, a shared interface, or the build configuration. When unsure, add the dependency. An item is ready when the user has agreed to it and its dependencies are integrated. A dropped item is never ready. Update the dependencies whenever an item is added, changed, or dropped. When an item is dropped, remove it from the dependencies of other items, and check whether their decisions still hold without it.

Add an item only when the user has agreed to it, as the user's rules for approval say. Without such rules, a question is not approval, and approving one item does not approve others. Judge these cases as follows:

- A request, or a handoff the user passes in to be done, is agreement to the changes it asks for, not to its open questions, options, or deferred changes.
- A request to fix a bug, refactor, or improve performance is agreement to the repair, execution, or attempts that `fix-bug`, `refactor`, or `optimize` hands over, not to the questions its diagnosis, plan, or target raised.
- An item marked `now` in a note taken in with `collect` is agreed, because the user approved it in the fork.
- Work a hub sends is agreed as far as the hub says the user approved it, as the `coordinate` skill says.

When later discussion changes an item that is not yet implemented, update its decision. When it changes an item already in progress or integrated, add a new item.

## Run a batch

Start a batch only in these cases:

- The user asks to implement or queue agreed items, such as "queue this" or "do the next three agreed items".
- The user hands over work to be done, such as a single change or a handoff passed in to be done.
- `fix-bug`, `refactor`, or `optimize` hands over its repair, execution, or attempts.
- `collect` brings in agreed items marked `now`.
- A hub sends this session agreed work.

When the user asks to implement or queue agreed items, or hands over work to be done, queue each change the request or handoff asks for and start the batch. Start ready items from the batch in queue order, up to N at once, and start more as items are integrated and their dependents become ready. Record each item's start time in the queue when it starts, read with [queue-time.sh](scripts/queue-time.sh).

Give each item its own background agent with a fresh context, not one that copies this conversation, unless it is a small change that goes to a fork, as below. Start it from the tip of the user's branch, with its own worktree and build directory when the tools allow. When the project documents how to seed a new worktree's build directory, such as by copying the main checkout's, seed it that way, or tell the agent to, before its first build. Otherwise the build starts empty. A chain of dependent items may go to one agent in order.

A small change, a few lines in one unit with no open design question, goes to a background fork of this session instead when the tools can fork, such as Claude Code's `fork` agent type. The fork already has the context, so it skips a fresh agent's start-up, which can take longer than the edit itself. Start it in its own worktree as above. It runs on this session's model and does not review its own commits, as `worktree-agent.md` says. Larger items keep fresh agents, whose independent context is worth the start-up.

When the agent tool lets the caller choose a model, start each implementer on the tier that fits the kind of work, with Claude Code's models as examples:

- The cheapest tier, such as Haiku, for contained items, even across a few files, such as docs, tests, plain renames, a removal, or a change inside one or two units.
- The middle tier, such as Sonnet, for work across several units that needs judgment at each place, such as a feature that spans several units, and for broad sweeps other than plain renames.
- The most capable tier, such as Opus, for bugs, performance work, investigations, and items whose decision leaves design questions open.

A repair whose cause `fix-bug` confirmed or the user or the report states as fact, with no design question open, is tiered like other contained items, by the kind of work.

Reviews, including the review of such a repair, and the fixes of blocking or major findings also run on the most capable tier. The two trials are the exceptions: middle-tier reviews of cheapest-tier items, below, and middle-tier fixes of major findings, under "Integrate and report".

Throughout this skill, "the most capable model" means the most capable tier's model, Opus in Claude Code, for implementers, reviews, and fixes alike. Use a costlier model, such as Fable, only when the user names it.

Choose each item's model by these rules:

- Choose by the kind of work, not by the number of lines or files, since neither alone predicts where a cheaper model misses.
- An item can run on a cheaper tier when you settle its design details with the user before queuing it, so its decision leaves no design question open. Use the `design` skill when the details need alternatives compared.
- Note the model and the reason in the item's decision. The user may name a different model for an item. Note it in the decision too.
- A chain of items runs on the most capable tier any of its items needs.
- A fork runs on this session's model, which follows from sending the item to a fork, not from a model choice.

The review model is the most capable model, or this session's model when the tool offers no choice. Run each review of an implementer's commits on it, never on a cheaper implementer's model.

Trial of middle-tier reviews of cheapest-tier items, to remove cleanly later:

- For an item implemented on the cheapest tier, the review model is the middle tier instead. The reviewer is still a different and stronger model than the implementer.
- Items implemented on the middle or most capable tier, forks, and reviews of the fixes of blocking or major findings keep the most capable model.
- After the middle-tier review of each cheapest-tier item, and before any blocking or major finding is fixed, also run `review-code` yourself on the most capable model over the item's commits, even though they were already reviewed.
- In the item's measurements line, record both reviews' findings by severity, and each review's model with its version, such as Sonnet 5.6, and its tokens or cost when the tools report them. Name any finding the most capable review caught that the middle-tier review missed.
- When a finding that the middle-tier review missed is blocking or major, tell the user in the item's report that it ends this trial.

Pass each agent a brief with:

- The agreed decisions themselves, not only a pointer to the queue.
- The hash of the tip of the user's branch as the base commit.
- Whether other agents run at the same time.
- Whether the agent is a fork of this session.
- The review model, when the implementer runs on a cheaper one.
- An instruction to read [worktree-agent.md](worktree-agent.md) first and follow it, with that file's absolute path in this skill's installed directory.

Do not copy the rules of `worktree-agent.md` into the brief, so each agent reads the current version even when this session's copy of the skill is older. In the brief, do not ask for a longer report than `worktree-agent.md` sets. When you need more detail on an item, read its diff or ask its implementer.

Checks that need a resource only one run can use, such as a GPU, a display, a fixed port, or a shared build directory, must not overlap. When several implementers run, they skip those checks and name them in their report, as `worktree-agent.md` says. The main agent runs them once no implementer runs, and records in the queue which integrated items still await them. Run them at the latest before the user's branch goes into the main branch.

If background agents are unavailable, say so and implement the batch in the foreground, choosing the skill per item as `worktree-agent.md` says. If they cannot run concurrently, run them one at a time.

While a batch runs, keep discussing the next items and adding agreed ones to the queue. When an item runs past about twice its estimate, or the user asks how long is left, check its agent's actual state, such as its commits, its worktree's status, and its checks' log, and report it. Past about twice its estimate, report that state rather than a new estimate.

When an implementer stalls or fails the same way twice, restart it once on its tier. If it is stuck again, judge the item again with what the stall showed, and give it to a stronger tier from its base commit, the most capable one when unsure. When the most capable tier is stuck, report it to the user. Record each restart and takeover in the item's measurements.

## Integrate and report

Integrate finished items one at a time, in dependency order. Read each item's diff against its agreed decision. Decide whether to review it with `review-code`:

- Use `review-code` unless the implementer reports that a fresh agent on the review model reviewed its commits. You did not write an item a fresh background agent implemented, so your review of it is independent.
- Always review a fork's commits with `review-code` on the review model. A fork shares this session's context, so `review-code` runs the review in a fresh agent.
- Also use it when an item's commits go beyond its decision or the implementer reports a finding it did not resolve. The exception is a blocking or major finding it left unfixed as `worktree-agent.md` says when its brief names a review model.
- An item you implemented in the foreground was already reviewed through the skill it used, so do not review it again unless that review was a self-review.
- Skip the review when an item's commits only add, update, or remove work-in-progress records, such as a backlog note or a record in `.scratch/`, under the conditions in the user's rules for Git and checks. Without such rules, review them like other commits.

Brief each review by the item's size and risk. For a contained item, the reviewer reads the diff and the code it affects, without broad test reruns or experiments. A larger or riskier item gets a broader brief. Do not review a whole branch or item again when each of its commits was already reviewed and none changed since its review, unless the per-commit reviews could not see an interaction between the commits.

Grade each review's findings on `review-code`'s severity scale, or have its reviewer grade them. Design findings go to the user as recommended changes, as `review-code` says. Pass on to the user any note from a review that real saved data would be lost, also when an implementer reports it. Without a model choice, every fix runs on the session's model. Otherwise, fix the findings of your review, and those the implementer left unresolved, by their severity:

- Give minor findings and nits to an agent on the implementer's model, such as the implementer resumed with them.
- Run the fix of a blocking or major finding on the most capable model, except in the trial of middle-tier fixes of major findings, below.
- If a blocking or major finding remains after the most capable model's fix and the implementer ran on a cheaper model, have the most capable model redo the item from its base commit. If the implementer did not run on a cheaper model, report the remaining finding to the user.

Trial of middle-tier fixes of major findings, to remove cleanly later:

- On an item implemented on the cheapest or middle tier, fix a major finding on the middle tier instead. The implementer, resumed, fixes it when it runs on that tier. Otherwise, a fresh middle-tier agent does.
- Name the most capable model as the review model in the fresh agent's brief, so it leaves any remaining blocking or major finding to you.
- When the item also has a blocking finding, have one agent on the most capable model fix both.
- Major findings on items that a fork or the most capable tier implemented keep the most capable model.
- If a blocking or major finding remains after a middle-tier fix, have the most capable model fix it. The rule above on redoing the item applies only when one still remains after that second fix.
- Record in the item's measurements line the model that fixed each major finding, and whether the review of that fix found a blocking or major finding.

Review each fix by what it fixes:

- Always review the fix of a blocking or major finding on the most capable model, to decide whether the item must be redone.
- A fix of minor findings or nits that applies the reviewer's suggestions exactly, and changes nothing else, needs no new review.
- Review any other fix on the review model.

Bring in each item's commits by these rules:

- Take an implementer's commits from its branch in Git, never from a hash in its report, since a reported hash may be wrong.
- Bring them onto the user's branch as the user's rules for Git and checks say. Without such rules, fast-forward, rebasing onto the branch tip first if it moved, and rerun the required checks if rebasing changed the commits.
- Record the checks the implementer skipped for a shared resource in the queue, to run as the rule on shared-resource checks under "Run a batch" says.
- Run the rebase, the checks it reruns, any other checks the implementer skipped, and the fast-forward as one background command, so the user can keep writing while they run, and report when it ends. If it stops on a conflict or a failing check, handle that in the foreground as the rules above say, then run the rest in the background again.

Then finish the item:

- Update the queue, including the item's measurements, its integration time, and the minutes since its start, read with [queue-time.sh](scripts/queue-time.sh) and the start time.
- Update or remove the backlog items the item finished or changed, as the user's rules for project knowledge say, and commit that. Without such rules, do the same.
- Remove the worktree, and delete the implementer's branch with `git branch -d`.
- Start items that became ready.
- Stop the integrated implementer, and each implementer you replaced after a restart, a takeover, or a redo, if the tools still list it as running or waiting, such as with Claude Code's `TaskStop`, as the user's rules for delegating work say. Without such rules, do the same.

A conflict or failing check between items run in parallel means their footprints were misjudged. Record the dependency, and report the miss so later footprint estimates improve.

Start each item's report with its result, when its skill produces one, such as an investigation's answer, the metric's values, that a repair's reproduction now passes, or what stays unverified without one, and the cause when it differs from the item's, or a refactoring's preservation evidence and what became simpler. Then give what changed, its commits, and the checks and their results. After that:

- Order its questions, the choices to ask about, and the rest as the user's rules for writing say. Without such rules, give each question after what it depends on.
- Report and judge the choices the implementer made beyond the agreed decision as the user's rules for approval say. Without such rules, list every one, and recommend changing any that `review-code` would report as a design finding. State when there were none.
- Raise any blocking question in the discussion.

Follow the user's and the project's rules for branches and commits. Without such rules, start from a branch other than the main branch, and bring the user's branch into the main branch only when the user asks. Run that merge and the checks it reruns as a background command too.

Before bringing the user's branch into the main branch, check the project's backlog for other items the work made outdated, update or remove them, and commit that, as the user's rules for project knowledge say. Without such rules, do the same.

## Finish the queue

When the queue is done, finish the plan file in one of two ways:

- With the project's conventions, follow them.
- Without such conventions:
  1. Record each item's final status and move lasting decisions into the permanent docs. Commit that move on its own first, after the checks the project requires for it.
  2. Stage only changes that belong with removing the queue, such as removing a pointer to the queue from another record, and run the checks the project requires for them.
  3. Run [finish-queue.sh](scripts/finish-queue.sh) with the plan file's path. It commits the plan file alone, so the queue stays in history, and skips that commit when the file has no changes. It then deletes the file in a second commit together with everything else staged. Pass `--record-message` and `--remove-message` when the project's commit conventions call for messages other than the ones it derives from the file name, and `--trailer` for each trailer the commits need. Check the files it lists for each commit. If a commit fails, fix the cause and rerun the same command.
