# Queue: create-project and the layers' limits on name and description

Update to the draft `create-project` skill on branch `create-project`, from the hub session coordinating the project-template effort.

## 1. Read the README's limits before settling the name and description

- Decision: in `skills/engineering/workflow/create-project/SKILL.md`, section "Gather what the project needs", have the agent read the template README before it suggests or settles the path, name, and description. It reads three parts: the Requirements, what each layer the project will likely use gives a project, and the rules for `create`'s arguments. A layer can limit the name or the description, or need a program installed, and `create` fails otherwise.
  - The languages may come in the same round of answers as the name and description, so the agent also checks the answers against those parts before running `create`, and asks again only about what does not fit.
  - Point to the README's parts. Do not copy the limits, such as Cargo's rules for names.
  - Keep the rest unchanged apart from wording the change requires.
- Model: a fork of this session (a few lines in one section). Review with `review-code` on the most capable model.
- Footprint: the skill's SKILL.md, section "Gather what the project needs".
- Depends on: none.
- Status: integrated.
- Commits: b53a735, b3afed0, cac941d.
- Times: started 2026-12-21 19:49, integrated 2026-12-21 19:51, 2 minutes. Implementer run 22 s, fixes 13 s.
- Measurements: fork on this session's model (Opus 5.5), no restarts, stalls, or takeovers. Review (Opus): 0 blocking, 0 major, 3 minor, 1 nit, fixed in one round; the second look found 1 nit, applied by the main agent exactly as suggested. No escalation. First run of the required checks passed. Tokens: implementer 258k, first review 59k.
