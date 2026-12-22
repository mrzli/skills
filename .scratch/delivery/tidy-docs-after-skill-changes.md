# Queue: the tidy-docs run that two skill changes missed

Source: the user, on 2026-12-22. The `queue-work` model changes (a556f64..b3fdc1d) and `create-project`'s confirmation step (b3fdc1d..d791843) were merged without loading `writing-skills` and `writing-text`, and without running `tidy-docs` over the whole repository, which AGENTS.md requires after every skill change.

## 1. Apply the writing skills and run tidy-docs

- Decision: apply `writing-skills` and `writing-text`, with its `tells.md`, to the text those two ranges changed and the sections around it. Then run `tidy-docs` with its default scope, the entire repository. Keep every rule, requirement, trial, and invocation setting as it is. A change of meaning is a question to report, not an edit.
- Model: Opus, a fresh agent (judgment across all skill text, where a wording change can alter a rule).
- Footprint: all Markdown in the repository.
- Depends on: none.
- Status: integrated on branch `tidy-docs-after-skill-changes`.
- Commits: cf0230e, d721292, 6529561, e0d4044.
- Times: started 2026-12-22 13:11, integrated 2026-12-22 13:17, 6 min since 2026-12-22 13:11.
- Measurements: Opus, no restarts, 219k tokens; Opus review: 0 blocking, 1 major (a list form dropped part of the queue update), 1 minor, 4 nits, 2 fix rounds by the implementer, none open.

## 2. Block pushing skill changes whose required steps did not run

- Decision (the user, 2026-12-22): a pre-push check for this repository only, so Git, not an agent's memory, enforces the steps.
  - `scripts/check-skill-steps.py`, Python standard library only. Git runs it before a push. When the pushed commits, compared with what the remote already has, change files under `skills/`, it looks in Claude Code's session logs (`~/.claude/projects/`, including subagent logs) for the skills `writing-skills`, `writing-text`, and `tidy-docs` being loaded for this repository, its worktrees included, since that work began. If any is missing, it names it, says what to do, and fails, so Git cancels the push. Pushes without skill changes pass at once.
  - Only a real load counts: a `Skill` tool call or the user's own slash command. Text about the skill, a brief that names it, a copy of an older load in a fork's inherited log, or a load before the work began does not count.
  - It lists the repository's tracked Markdown files that seem not to have been opened since the work began, as a warning that never blocks.
  - When it cannot find or read the logs, or does not recognize their format, it fails and says why. The format is undocumented. The user accepted relying on it. Say so in the script, and cover it with a test. Codex logs are not supported, and the message says so.
  - `scripts/sync-skills.sh` adds the hook to the repository's own Git configuration (`hook.skill-steps.event` = `pre-push`, `hook.skill-steps.command`), never the global one, and running it again changes nothing. The global gitleaks hook keeps running. Use only what Git documents for configured hooks.
  - Tests in `scripts/tests/` for the script and for the hook's setup, in temporary repositories with fixture logs, including a real `git push` to a temporary local remote that is blocked and one that passes.
  - Acceptance on the real logs, without pushing: the check fails for a556f64..b3fdc1d and for b3fdc1d..d791843, naming the skills that were not loaded.
- Model: Opus, a fresh agent (what counts as the start of the work, and as a load in the logs, is still open).
- Footprint: scripts/check-skill-steps.py, scripts/sync-skills.sh, scripts/tests/, and a line in the README if it describes the scripts.
- Depends on: none. Item 1 edits only Markdown.
- Status: integrated on branch `tidy-docs-after-skill-changes`. The hook is set by running `scripts/sync-skills.sh` after the merge.
- Commits: 813bd66, 4ca21df, 1ac2a5f.
- Times: started 2026-12-22 13:17, integrated 2026-12-22 13:28, 11 min since 2026-12-22 13:17.
- Measurements: Opus, no restarts, 149k tokens; Opus review: 0 blocking, 2 major, 5 minor, 2 nits, then 0/0/1 minor/2 nits, 2 fix rounds by the implementer. One major is a stated limit: one load of each skill covers every skill change in a push. Acceptance holds for the logs as of each push, since later loads count too.
