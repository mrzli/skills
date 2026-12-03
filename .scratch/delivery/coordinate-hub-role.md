# Queue: the coordinate hub is whichever session starts the effort

Source: handoff `/tmp/handoff-skills-from-personal-coordinate-hub-role.md` (2026-12-03), copied to `coordinate-hub-role-handoff.md` here.

## 1. Make the hub a role of the starting session

- Decision: update `skills/conversation/coordinate/SKILL.md` as the handoff says. The hub is whichever session starts the effort, usually the repository session where the need came up; a parent-folder session is optional. One participant is a valid effort, covering a two-session conversation. "The hub never changes a repository" becomes "the hub never changes another session's repository": a hub inside a repository keeps working on it under its rules and is its owner for the effort, with no separate participant there. The user chooses the hub by asking a session to coordinate; a session never hands the effort to a separate hub on its own. No guidance on when a separate hub is better. Unchanged: participants talk only through the hub, approvals stay in participants' windows except the confirmed list, repositories without live sessions get handoffs, the hub announces the end. Adjust the description, README, `guide`, `handoff`, `.scratch/skills/collection-state.md` and routing cases where they assume a hub outside all repositories or at least two participants. Then the repository's skill-change steps: tidy-docs with default scope, `bash scripts/sync-skills.sh`, routing cases (not run).
- Model: Sonnet, since the decision is settled but the wording needs judgment in several places.
- Footprint: `skills/conversation/coordinate/`, README.md, `skills/conversation/handoff/SKILL.md`, `skills/engineering/workflow/guide/SKILL.md`, `.scratch/skills/collection-state.md`, `.scratch/skills/routing-cases.tsv`.
- Depends on: none.
- Status: in progress.
- Commits:
- Times: started 04:29.
- Measurements:
