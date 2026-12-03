# Queue: skill for coordinating sessions across repositories

Source: handoff `/tmp/handoff-skills-from-personal-coordination-skill.md` (2026-12-03), copied to `coordinate-skill-handoff.md` here, from a session in `~/projects/personal`.

## 1. Add the `coordinate` skill

- Decision: add `skills/conversation/coordinate/SKILL.md` (name and category chosen by the main session, as the handoff allowed: a verb next to `spawn`, `yield` and `collect`). The skill lets one hub session coordinate live participant sessions in other repositories by message during one cross-repository effort, following the handoff's roles, rules 1 to 8, and trial observations. Direct session-to-session conversations stay out of scope, with the design left open to them. Follow the repository's skill-change steps: tidy-docs with default scope, `bash scripts/sync-skills.sh`, routing cases per maintain-skills (not run until the user installs).
- Model: Opus, since writing the skill text leaves structure and boundary questions (with `handoff`, `spawn`, `collect`) open.
- Footprint: `skills/conversation/coordinate/`, `.agents/skills`, `.claude/skills`, `.scratch/skills/routing-cases.tsv`, possibly `handoff` and README or index docs that list skills, `.scratch/skills/collection-state.md`.
- Depends on: none.
- Status: integrated.
- Commits: 6a4c48a, 7801d3d.
- Times: started 04:15, integrated 04:21, 6 min (implementer run 4.4 min).
- Measurements: Opus; no restarts; review by a fresh Opus agent: 0 blocking, 1 major, 5 minor, 3 nits, fixed in one round by the implementer (same model as review); main-session read of the fix found nothing; required checks: tidy-docs ran only on edited files, so item 2 runs the full pass; 110k tokens.

## 2. Run tidy-docs with its default scope

- Decision: run the repository-local tidy-docs skill over the whole repository, as AGENTS.md requires after every skill change, since item 1 ran it only on the files it edited. Its edits belong to the same change. Then `bash scripts/sync-skills.sh`, and routing cases for any skill whose text it changes.
- Model: Sonnet, since judging wording across many documents needs judgment at each place.
- Footprint: any documentation file in the repository.
- Depends on: 1.
- Status: integrated.
- Commits: cba93cb.
- Times: started 04:22, integrated 04:25, 3 min (implementer run 1.3 min).
- Measurements: Sonnet; no restarts; no review agent (wording only, read by the main session: no findings); 100k tokens.
