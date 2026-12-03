# Queue: clarify the coordinate hub's two roles and message routing

Source: the updated handoff `/tmp/handoff-skills-from-personal-coordinate-hub-role.md` (changed 2026-12-03 04:36, after its first version was merged), copied to `coordinate-hub-clarify-handoff.md` here.

## 1. State the hub's two roles and that all messages pass through it

- Decision: in `skills/conversation/coordinate/SKILL.md`, say that a hub inside a repository also does that repository's work for the effort under its own rules, like a participant would: it is both the hub, holding the effort's information, and the owner of its own repository. State plainly, also for an effort with one participant, that all messages go through the hub and participants never message each other, so the hub knows everything that happens in the effort. Then tidy-docs, `bash scripts/sync-skills.sh`.
- Model: fork of the main session (small change in one unit, no open design question).
- Footprint: `skills/conversation/coordinate/SKILL.md`, possibly `.scratch/skills/collection-state.md`.
- Depends on: none.
- Status: integrated.
- Commits: baf7fe8, plus review fixes.
- Times: started 04:37, integrated 04:38 (fork run 0.4 min, review 0.4 min).
- Measurements: fork on Opus; review by a fresh Opus agent: 0 blocking, 0 major, 1 minor, 1 nit, both applied as suggested by the main session; 124k tokens.
