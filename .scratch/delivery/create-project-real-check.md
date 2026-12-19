# Queue: create-project fixes from the check against the real commands

Fixes to the draft `create-project` skill on branch `create-project`, found by checking it against project-template's README and commands on its branch `project-template` (f89a75b), including a real `create` run in a scratch folder.

## 1. Match the skill to the real commands and the README

- Decision: in `skills/engineering/workflow/create-project/SKILL.md`:
  - After the marks are filled, do the README's "After create" steps that apply, such as writing the project's specifics in the tooling layer's `tools/docs/conventions/project.md`, making `bin/dev verify` the project's required check, and the rule for root Oxlint or oxfmt runs. Point to that README section instead of copying its list. Its first and last steps (fill and commit, push) are the skill's own "Fill", "Commit", and push steps.
  - Some starting files carry no fill mark, so `bin/dev unfilled` does not list them: the backlog (`.scratch/backlog.md`) and `tools/docs/conventions/project.md` today. The skill still writes their content, as "What each file says" and the README's "After create" describe. Say this in "Fill the starting files", and note that `unfilled` only finds marks.
  - A mark may say how to resolve it besides replacing it, such as "remove this mark when it has none yet". Replace or resolve each mark as it says.
  - In "Create", the GitHub-repository failure: `create` either says to run `repo create` when the repository was not created, or prints the command that sets `origin` when only that failed. Run the one it gives, before any push.
  - Keep the rest unchanged apart from wording the change requires.
- Model: a fork of this session (several spots in one skill, decisions settled). Review with `review-code` on the most capable model.
- Footprint: the skill's SKILL.md.
- Depends on: none.
- Status: in progress.
- Times: started 2026-12-19 18:07.
