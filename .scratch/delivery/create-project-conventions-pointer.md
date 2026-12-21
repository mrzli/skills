# Queue: create-project points AGENTS.md at the shared conventions

Fix to the draft `create-project` skill on branch `create-project`, found by a real `create` with `base,tooling,languages/rust` at project-template a3cc090. The rest of that run matched the skill: one first commit, 9 fill marks, none left after filling, and `bin/dev verify` passed.

## 1. Have AGENTS.md point to the shared conventions

- Decision: in `skills/engineering/workflow/create-project/SKILL.md`, section "Fill the starting files", the AGENTS.md bullet also has the agent write a rule that points to each folder of shared conventions the project has under `docs/conventions/shared/`, such as `base/` and `rust/`, to read before changing code, tests, or documentation. Neither the root AGENTS.md that the template starts nor its fill marks mention those folders, so agents would never read them. Keep the bullet's other content.
- Model: a fork of this session (one bullet). Review with `review-code` on the most capable model.
- Footprint: the skill's SKILL.md, one bullet.
- Depends on: none.
- Status: integrated.
- Commits: ef46b3d, 595a68a, 8c54cee.
- Times: started 2026-12-21 19:59, integrated 2026-12-21 20:02, 3 minutes. Implementer run 14 s, fixes 20 s.
- Measurements: fork on this session's model (Opus 5.5), no restarts, stalls, or takeovers. The review (Opus) covered the whole branch: 0 blocking, 2 major, 5 minor, 3 nits. One major went to project-template, and the rest were fixed as suggested. The fix review found the other major resolved, 1 minor and 2 nits, applied by the main agent exactly as suggested. First run of the required checks passed. Tokens: implementer 296k, review 121k.
