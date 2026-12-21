# Queue: create-project points AGENTS.md at the shared conventions

Fix to the draft `create-project` skill on branch `create-project`, found by a real `create` with `base,tooling,languages/rust` at project-template a3cc090. The rest of that run matched the skill: one first commit, 9 fill marks, none left after filling, and `bin/dev verify` passed.

## 1. Have AGENTS.md point to the shared conventions

- Decision: in `skills/engineering/workflow/create-project/SKILL.md`, section "Fill the starting files", the AGENTS.md bullet also has the agent write a rule that points to each folder of shared conventions the project has under `docs/conventions/shared/`, such as `base/` and `rust/`, to read before changing code, tests, or documentation. Neither the root AGENTS.md that the template starts nor its fill marks mention those folders, so agents would never read them. Keep the bullet's other content.
- Model: a fork of this session (one bullet). Review with `review-code` on the most capable model.
- Footprint: the skill's SKILL.md, one bullet.
- Depends on: none.
- Status: in progress.
- Times: started 2026-12-21 19:59.
