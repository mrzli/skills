# Queue: alternative layers in create-project

From a handoff by `project-template` (its commit de2a280), passed in by the user on 2026-12-30.

## 1. Cover alternative layers and added list items in create-project

- Decision: change `skills/engineering/workflow/create-project/SKILL.md` in three places.
  - "Pick the layers": some layers are alternatives that start the same files, such as `apps/browser-plain` and `apps/browser-react`, which both start the app in `apps/web/` on top of `apps/browser`. `apps/browser` alone starts no page. Pick one of them, and ask the user when the project's framework is not settled.
  - "Create": `create` also refuses, before it writes anything, a list with two layers that start the same file, and names the two. Removing one follows "Pick the layers", and the user confirms the changed plan again, as for a missing required layer.
  - "Fill the starting files", on merged JSON files: the template owns some fields and entries, and also items it adds to a list, such as `./.oxlintrc.react.base.json` in `extends` of `.oxlintrc.json`. A sync adds such an item again when it is missing, so do not remove it.
- Also part of the change: the steps for skill changes in `AGENTS.md`, with routing cases only if the description or routing changes, which this decision does not call for.
- Implementer: a background fork, since this is a few lines in one file with no open design question.
- Footprint: that `SKILL.md`, and whatever its `tidy-docs` run finds.
- Depends on: nothing.
- Status: in progress.
- Times: started 2026-12-30 01:54.
