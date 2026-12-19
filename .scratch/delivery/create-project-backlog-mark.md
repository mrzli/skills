# Queue: create-project after the backlog mark and the path requirement

Update to the draft `create-project` skill on branch `create-project`, from the hub session. Source: project-template's branch `project-template` at 6663d48.

## 1. Drop the backlog workaround and state the path requirement

- Decision: in `skills/engineering/workflow/create-project/SKILL.md`:
  - The base layer's `.scratch/backlog.md` now ends with a fill mark (`<!-- fill: the first items, each a heading with a short description -->`), so `bin/dev unfilled` covers it. Remove the skill's sentences saying the backlog carries no mark and must be written anyway. The skill fills the backlog by replacing that mark, following the backlog bullet in "What each file says". Keep that `tools/docs/conventions/project.md` carries no mark and stays with the README's "After create" steps, reworded so it stands without the backlog sentence.
  - In "Gather what the project needs", the path: a project with the tooling layer must sit at `~/projects/personal/<owner>/<name>`, since the tooling finds the template's libraries two folders up, as the template README's Requirements say. Say that instead of only suggesting a path from where other projects live, and point to the README's Requirements as the authority.
  - Keep the rest unchanged apart from wording the change requires.
- Model: a fork of this session (two spots in one skill). Review with `review-code` on the most capable model.
- Footprint: the skill's SKILL.md.
- Depends on: none.
- Status: in progress.
- Times: started 2026-12-19 18:10.
