# Queue: skill for coordinating sessions across repositories

Source: handoff `/tmp/handoff-skills-from-personal-coordination-skill.md` (2026-12-03), from a session in `~/projects/personal`.

## 1. Add the `coordinate` skill

- Decision: add `skills/conversation/coordinate/SKILL.md` (name and category chosen by the main session, as the handoff allowed: a verb next to `spawn`, `yield` and `collect`). The skill lets one hub session coordinate live participant sessions in other repositories by message during one cross-repository effort, following the handoff's roles, rules 1 to 8, and trial observations. Direct session-to-session conversations stay out of scope, with the design left open to them. Follow the repository's skill-change steps: tidy-docs with default scope, `bash scripts/sync-skills.sh`, routing cases per maintain-skills (not run until the user installs).
- Model: Opus, since writing the skill text leaves structure and boundary questions (with `handoff`, `spawn`, `collect`) open.
- Footprint: `skills/conversation/coordinate/`, `.agents/skills`, `.claude/skills`, `.scratch/skills/routing-cases.tsv`, possibly `handoff` and README or index docs that list skills, `.scratch/skills/collection-state.md`.
- Depends on: none.
- Status: in progress.
- Commits:
- Times: started 04:15.
- Measurements:
