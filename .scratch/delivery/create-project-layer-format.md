# Queue: create-project and the decided layer format

Update to the draft `create-project` skill on branch `create-project`, from the hub session coordinating the project-template effort. Source: project-template's `.scratch/design/project-template.md`, section "Layers".

## 1. Use `bin/dev layers` and the fill marks

- Decision: in `skills/engineering/workflow/create-project/SKILL.md`:
  - "Pick the layers": take the layers from `bin/dev layers`, run from project-template, instead of the README. It prints each layer's path, its one-line description, the layers it requires, and its starting files. Required layers come from that output (each layer's `sync.json` holds `description` and `requires`), so the agent can include them before running `create`. Keep the refusal handling for a missing required layer.
  - The opening paragraph: the README stays the reference for `create`'s interface; layers come from `bin/dev layers`.
  - "Fill the starting files": `create` fills the project's name, owner, and description itself. The starting files the skill must write are the ones `bin/dev layers` lists for the chosen layers, and each part to write carries a mark like `<!-- fill: the project's purpose -->`, which `create` leaves in place. Replace every mark with the text it asks for, keeping the existing guidance on what AGENTS.md, the README, the architecture document, and the backlog say. Finish with a search for `<!-- fill:` across the project that finds nothing.
  - Merged files belong to the template: JSON files with owned fields, and text files with a marked block that the template's sync keeps up to date. Do not edit the owned fields or inside those blocks. Project-specific text goes outside them.
  - Replace the general "Remove every placeholder and every template instruction meant for this step" with the fill-mark search. Adjust the completion criteria at the top ("no placeholder or template text left") to match.
  - Keep the rest of the skill unchanged apart from wording the change requires.
- Model: a fork of this session (several spots in one skill, decision fully specified). Review with `review-code` on the most capable model.
- Footprint: the skill's SKILL.md.
- Depends on: none.
- Status: integrated.
- Commits: aa32eb7, fec918b.
- Times: started 2026-12-19 17:11, integrated 2026-12-19 17:14, 3 minutes. Implementer run 38 s, fixes 12 s.
- Measurements: fork on this session's model (Opus 5.5), no restarts, stalls, or takeovers. Review (Opus): 0 blocking, 0 major, 5 minor, 1 nit, fixed in one round exactly as suggested, no escalation. First run of the required checks passed. Tokens: implementer 176k, review 55k.
