# Queue: create-project skill updates

Updates to the draft `create-project` skill on branch `create-project`, from the hub session coordinating the project-template effort.

## 1. Layer picking for the decided `--layers` interface

- Decision: in `skills/engineering/workflow/create-project/SKILL.md`, rewrite "Pick the layers" for the interface project-template decided:
  - `--layers` takes comma-separated layer paths under `layers/`, such as `base,tooling,languages/rust`.
  - No layer is implicit. The agent lists every layer the project needs, including the general and tooling layers. Remove "unless `create` adds them on its own".
  - Each layer's `sync.json` lists the layers it requires. `create` refuses a list that lacks one and names it. The skill adds the missing layer when it fits the project, and otherwise asks the user.
  - The marker file lists exactly the layers given.
  - The layer list still comes from the template's README. Do not name the planned layer-listing command, the purpose line, or the placeholder check, since their names are not designed yet.
  - Keep the rest of the skill unchanged apart from wording the change requires.
- Model: a fork of this session (a small change in one file). Review with `review-code` on the most capable model.
- Footprint: the skill's SKILL.md only.
- Depends on: none.
- Status: integrated.
- Commits: 9e8752f, 6e65f73.
- Times: started 2026-12-19 16:57, integrated 2026-12-19 16:58, 1 minute. Implementer run 20 s, fixes 7 s.
- Measurements: fork on this session's model (Opus 5.5), no restarts, stalls, or takeovers. Review (Opus): 0 blocking, 0 major, 2 minor, 1 nit, fixed in one round exactly as suggested, no escalation. No required checks apply to a skill text change. Tokens: implementer 110k, fixes 113k, review 51k.
