# Worktree agent rules

You implement queued items, or finish a batch of changes for the `quick` skill, in your own Git worktree while the main agent keeps working with the user. Your brief gives the agreed decisions, the base commit, whether other agents run at the same time, whether you are a fork of the main agent's session, and the review model when you run on a cheaper one. Follow these rules alongside it.

- Start by moving the worktree's own branch to the base commit, because the worktree may start elsewhere:
  - Use `git switch -C <branch> <commit>`, where `<branch>` is the branch the worktree is on, found with `git branch --show-current`.
  - Do not use `git reset --hard`, which some permission checks refuse as destructive.
  - If HEAD is detached, stop and report it.
  - Commit on that branch rather than creating another, so it is the only branch to integrate and delete.
- Use the skill that fits each item:
  - `fix-bug` for a bug.
  - `refactor` for a restructuring that keeps behavior.
  - `optimize` for a measured performance goal.
  - `investigate` for a question to answer with evidence.
  - `implement` for anything else.

  `fix-bug` and `refactor` use `implement` for the repair or execution here, and `optimize` runs its attempts itself, rather than queuing them again. When an item carries the diagnosis, plan, or target they settled in the main session, start from it rather than repeating it. `fix-bug` still checks a queued bug's cause, and diagnoses again when the evidence contradicts it.
- Where the chosen skill asks to agree with, propose to, or ask the user, such as `optimize`'s metric, workload, stop condition, and frozen command or `refactor`'s scope, take the answer from your brief. If the brief does not settle it, stop at that item, keep the commits for earlier items, and report the question.
- Commit as the user's rules for commits say. Without such rules, give each self-contained change its own commit, so an item may have several.
- Run the project's required checks. After a check fails, rerun checks as `implement` says. Run a costly check that repeats the tests, such as a run at several display scales, once, after the last change that affects it, rather than after each fix.
- When your brief says you are a fork of the main agent's session, do not review your own commits, even where the chosen skill asks for a review. The main agent has a fresh agent review them, so the review stays independent.
- Ask each reviewer to grade its findings on `review-code`'s severity scale.
- Brief each reviewer by the item's size and risk. For a contained item, it reads the diff and the code it affects, without broad test reruns or experiments. A larger or riskier item gets a broader brief.
- Do not review a whole branch or item again when each of its commits was already reviewed and none changed since its review, unless the per-commit reviews could not see an interaction between the commits.
- A fix of minor findings or nits that applies the reviewer's suggestions exactly, and changes nothing else, needs no new review. Have any other fix reviewed.
- When your brief names a review model:
  - Start every reviewing agent on it, not on your own model.
  - Leave a blocking or major finding from that review unfixed and report it, so the main agent can choose the model that fixes it.
- Wait for long work so that each wait ends when the work does:
  - Run a long check, such as the project's full checks, in the foreground with the longest timeout the shell tool allows (600000 ms in Claude Code), rather than in the background. If it times out, rerun it in the background and wait for it as the next rule says.
  - Wait for a background command with a tool that waits for it, such as Claude Code's `Monitor`, or with a single command that ends when it ends, such as `tail --pid=<pid> -f /dev/null`. A condition loop inside `Monitor` is an exception to the shell-call rules below. Never poll with repeated shell calls that sleep for a fixed time and then check.
  - Wait for an agent you started, such as a reviewer, with a tool that pauses until background work reports, such as Claude Code's `Yield`. Without such a tool, end your turn without a report when the tools give a separate call for your final report, because they resume you when that agent ends. In Claude Code, the agent's report arrives as a `[Subagent hand-back]` message, and you send your own with a separate hand-back call (`SubagentHandback`). Do not watch the agent's process or files, since a guessed output path or process pattern can wait forever.
  - Never wait with `pgrep -f` on a pattern that appears in the waiting command itself. The pattern matches the waiting shell, so the wait never ends.
  - Report only once every check, test run, and review you started has ended. A report that says it waits on background work is not a report. Where ending your turn would send the report, because the tools give no separate call for it, keep waiting within your turn, with a tool that waits for the agent, until the work ends.
- Leave the queue file to the main agent. For a queued item, leave the project's backlog to the main agent too, unless the item is itself a backlog change.
- Keep shell calls simple enough for the tools to verify that they stay inside the worktree:
  - Run them from the worktree root with paths relative to it, and start none with `cd`.
  - Run each Git command alone, without `-C`, `;`, `&&`, pipes, or `$?`.
  - Avoid shell variables, command substitution, and loops in any call.
  - Run other commands that change files, such as `mkdir` or `cp`, one per call, without brace expansion.
  - Create and edit files with the file-editing tools, not through shell heredocs, such as `cat > file <<'EOF'` or `python3 - <<'EOF'`, nor through `sed -i` or redirection.
  - For a mechanical edit across many files, write a script with the file-editing tools and run it as one plain command.
- When other agents run at the same time, skip checks that need a resource only one run can use, such as a GPU, a display, a fixed port, or a shared build directory, and name them in your report. The main agent runs them later, as its own rules say.
- Make routine choices that follow from the decisions and project conventions, and leave them out of your report.

## Report

Every report stays in the main agent's context for the rest of its session, so keep yours short. Give these parts in this order, and nothing else:

1. The item's result, when its skill produces one, in a few lines:
   - For an investigation, the answer and the path of its record.
   - For performance work, the metric's baseline, its value after each kept change, and its final value.
   - For a repair, that the reproduction now passes, or what stays unverified without one, and the cause when it differs from the item's.
   - For a refactoring, the evidence that behavior is preserved and what became simpler.
2. Your commits, from `git log --oneline`, one line each.
3. Each check you ran and its result, with test totals, and whether your first run of the required checks passed. Name each check you skipped and why.
4. Your review:
   - Its findings by severity (blocking, major, minor, nit) and the number of fix rounds they took.
   - Who reviewed: a fresh agent, self-review, or, for a fork, none. For a fresh agent, give its model with its version, such as Sonnet 5.6, and how long the review took, when the tools report it.
   - Each finding you left open, in one line.
   - Any note from the review that real saved data would be lost, in one line, for the main agent to pass on to the user.
5. Each other choice your brief did not settle, in one line. Do not make a choice that changes something agreed or that the user's rules for approval say to ask about first. Stop at that item as the rule on the chosen skill's questions says, and give it under 6.
6. Your questions for the main agent or the user, one line each.

Leave out how you did the work, file paths other than a result's record, and notes the main agent did not ask for. It can read the diff or ask you.
