# Queue: the coordinate hub is whichever session starts the effort

Source: handoff `/tmp/handoff-skills-from-personal-coordinate-hub-role.md` (2026-12-03), copied to `coordinate-hub-role-handoff.md` here.

## 1. Make the hub a role of the starting session

- Decision: update `skills/conversation/coordinate/SKILL.md` as the handoff says. The hub is whichever session starts the effort, usually the repository session where the need came up; a parent-folder session is optional. One participant is a valid effort, covering a two-session conversation. "The hub never changes a repository" becomes "the hub never changes another session's repository": a hub inside a repository keeps working on it under its rules and is its owner for the effort, with no separate participant there. The user chooses the hub by asking a session to coordinate; a session never hands the effort to a separate hub on its own. No guidance on when a separate hub is better. Unchanged: participants talk only through the hub, approvals stay in participants' windows except the confirmed list, repositories without live sessions get handoffs, the hub announces the end. Adjust the description, README, `guide`, `handoff`, `.scratch/skills/collection-state.md` and routing cases where they assume a hub outside all repositories or at least two participants. Then the repository's skill-change steps: tidy-docs with default scope, `bash scripts/sync-skills.sh`, routing cases (not run).
- Model: Sonnet, since the decision is settled but the wording needs judgment in several places.
- Footprint: `skills/conversation/coordinate/`, README.md, `skills/conversation/handoff/SKILL.md`, `skills/engineering/workflow/guide/SKILL.md`, `.scratch/skills/collection-state.md`, `.scratch/skills/routing-cases.tsv`.
- Depends on: none.
- Status: integrated.
- Commits: ad52035, 9fc3597.
- Times: started 04:29, integrated 04:31 (implementer run 1.5 min).
- Measurements: Sonnet; no restarts; review by a fresh Opus agent: 0 blocking, 0 major, 2 minor, 1 nit, one fix round on Sonnet, one minor left open (item 2); tidy-docs ran only as a targeted search (item 2); 71k tokens.

## 2. Close the hub's write gap and run the full tidy-docs pass

- Decision: in `skills/conversation/coordinate/SKILL.md`, replace "The hub never changes another session's repository" with wording that the hub changes no repository except its own, since a repository without a live session gets a handoff and each repository has exactly one writer; match `.scratch/skills/collection-state.md`. Then run tidy-docs over the whole repository, as AGENTS.md requires, and `bash scripts/sync-skills.sh`.
- Model: Sonnet, since the tidy pass needs judgment across many documents.
- Footprint: `skills/conversation/coordinate/SKILL.md`, `.scratch/skills/collection-state.md`, any documentation file.
- Depends on: 1.
- Status: integrated.
- Commits: 71c627c.
- Times: started 04:31, integrated 04:32 (implementer run 0.8 min).
- Measurements: Sonnet; no restarts; reviewed by the main session: no findings; tidy pass found nothing, reading in full only the files the change touched, the rest unchanged since the full pass earlier on 12-03; 89k tokens.
