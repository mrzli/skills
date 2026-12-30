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
- Status: integrated.
- Commits: 623e0d1, 2d2e5d2 (review nits), 9fe879a (tidy-docs).
- Times: started 2026-12-30 01:54. Skill change integrated 2026-12-30 01:55, 1 minute later. Fork run 37 s, review 24 s, tidy-docs run 58 s.
- Measurements: implementer a fork on Opus 5.6, 105k tokens, no restarts, required checks passed on the first run, but its tidy-docs run was partial, so a Sonnet 5.6 agent reran it over all files (162k tokens). Review by a fresh Opus agent (72k tokens): 0 blocking, 0 major, 0 minor, 2 nits, one fix round, applied exactly as suggested.
