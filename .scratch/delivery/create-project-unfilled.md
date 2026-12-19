# Queue: create-project and bin/dev unfilled

Update to the draft `create-project` skill on branch `create-project`, from the hub session coordinating the project-template effort.

## 1. Check fill marks with `bin/dev unfilled`

- Decision: in `skills/engineering/workflow/create-project/SKILL.md`:
  - Replace the skill's own search for `<!-- fill:` with `bin/dev unfilled <path>`, run from project-template. It reads the project's layers from its marker file, checks each layer's starting files for that file format's fill mark, lists the marks left, and exits 1 when any remain. The skill runs it after filling and fills what it lists until it lists none. Update the completion criterion at the top to match (`bin/dev unfilled` lists no mark).
  - Fill marks take each format's form; `<!-- fill: the project's purpose -->` stays as the example for Markdown.
  - The marker file is `.project-template.json` at the project root, written only by `create`, `add`, and `sync`. The skill must not edit it. Name it where the skill mentions the marker file, and add it to the files the skill does not edit.
  - Keep the rest unchanged apart from wording the change requires.
- Model: a fork of this session (a few spots in one skill). Review with `review-code` on the most capable model.
- Footprint: the skill's SKILL.md.
- Depends on: none.
- Status: integrated.
- Commits: 251805f, 49438b3.
- Times: started 2026-12-19 17:17, integrated 2026-12-19 17:18, 1 minutes. Implementer run 30 s, fixes 10 s.
- Measurements: fork on this session's model (Opus 5.5), no restarts, stalls, or takeovers. Review (Opus): 0 blocking, 0 major, 2 minor, 1 nit, fixed in one round exactly as suggested, no escalation. First run of the required checks passed. Tokens: implementer 189k, review 53k.
