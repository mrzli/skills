# Leave outdated tests for later in quick mode

From the handoff written in the nereus repository on 2026-12-24. Its agent suggested this, and the user agreed to it on 2026-12-24.

## 1. Leave outdated tests for the end of the mode or batch

Status: in progress

Started: 2026-12-24 22:35

Decision:

- In "While on" of `quick`, when a change makes existing tests outdated, leave them until the user ends the mode or finishes a batch, and note them in the list of shortcuts. Update them earlier only when the change cannot work without them.
- "End" covers updating those tests along with adding the missing ones.
- Keep the addition short. The description and invocation settings do not change.

Footprint: `skills/engineering/delivery/quick/SKILL.md`. No routing case, since only `/quick` starts the skill and its description does not change.

Depends on: nothing.

Model: a fork, on the session's model (Opus 5.6), for a few lines in one skill with no open design question. Review on Opus.
