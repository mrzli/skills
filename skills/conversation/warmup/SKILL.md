---
name: warmup
description: Help the user get back into the current project after a break, with a very short summary of where the work stopped and a few small steps to rebuild context. Use when the user returns to a project after a day or more away.
disable-model-invocation: true
---

Get the user back into the current project quickly. Read only enough to know where the work stopped, not the whole history. Make no changes.

## Find where the work stopped

Read these, stopping once the picture is clear:

- The project's plan, queue, or progress files, such as `.scratch/delivery/` queue files, the project's backlog, and any handoff document for this project, such as `handoff-<this repository's directory>-from-*` in the operating system's temporary directory (`$TMPDIR`, else `/tmp`). Check that its first line names this repository as the target. The `collect` skill writes a changed handoff as a numbered revision, such as `-2`, so read only the highest-numbered revision of each. Report a handoff only when the repository's commits and records since the file's date do not already contain its change.
- The current branch, recent commits, unmerged branches, and uncommitted changes.
- The end of the previous agent session in this project. Run [last-session.sh](scripts/last-session.sh) from the project root. It prints the last messages of the most recent earlier Claude Code or Codex session, without tool output.
  - If the current session already holds earlier work, such as when it was resumed or continued, pass `--skip 0` to print the current session instead.
  - With `--skip 0`, check that the printed session ends with this request, so it is the current session and not a newer session, such as one opened by `spawn`. If it does not, raise `--skip` by one and check again, and tell the user when no printed session matches.

Prefer written records and the repository over the session when they disagree, and mention the mismatch.

## Summarize and give steps

Write at most five short lines: what the user was doing, where it stopped, and what is waiting on them.

Then give three to five small steps in order, from easy to slightly harder. Each step names one concrete thing to look at or do, such as a commit, a file, a check to run, or a pending decision, and says what the user will know afterward. A step that is a pending decision gets an ID, as the user's rules for IDs say. Without such rules, refer to it by its step number. Use the project's real names and commands. Prefer steps that are part of the real work, such as reviewing the last commit or settling the next decision, over exercises. End with the step that starts the next piece of work.

If the project has had activity in the last four weeks but its latest retrospective from `improve-workflow` is older than that, or there is none, add one line suggesting a retrospective with `improve-workflow`. Records are removed once nothing in them is open, so date the latest retrospective by the project's improvement record, by its record in `.scratch/workflow`, or by the latest commit that added or removed one, such as `git log -1 --diff-filter=AD --format=%cs -- .scratch/workflow`.

Stop after the steps. Wait for the user to start.
