# Queue: create-project drops its own conventions rule

## 1. Leave the conventions rule to the template

- Decision: project-template's base AGENTS.md now holds the rule to read the conventions before a change (master b1d65ad). In `skills/engineering/workflow/create-project/SKILL.md`, the AGENTS.md bullet of "Fill the starting files" drops its last two sentences: "Add a rule to read them before changing code, tests, or documentation, …" and "The template's AGENTS.md and its fill marks do not mention these folders, …". Keep the rest.
- Model: a fork of this session (two sentences removed). Review with `review-code` on the most capable model.
- Footprint: the skill's SKILL.md, one bullet.
- Depends on: none.
- Status: integrated.
- Commits: 57962e7.
- Times: started 2026-12-21 20:04, integrated 2026-12-21 20:05, 1 minutes. Implementer run 24 s.
- Measurements: fork on this session's model (Opus 5.5), no restarts, stalls, or takeovers. It caught and amended its own joined list line before the review. Review (Opus): no findings. Tokens: implementer 312k.
