# Queue: let the user answer the coordinate permissions list freely

Source: the updated handoff `/tmp/handoff-skills-from-personal-coordinate-hub-role.md` (changed 2026-12-03 04:48, section "The permissions answer is free"), copied to `coordinate-permissions-answer-handoff.md` here.

## 1. Free answer to the permissions list

- Decision: in `skills/conversation/coordinate/SKILL.md`, "Permissions": the participant asks the user to confirm the list, but the user may answer anything: approve all, refuse, approve a subset, or change or add conditions. The participant follows the answer and asks again only where it leaves something unclear. A plain yes still confirms the whole list without the user writing or copying anything. Adjust everything else that assumes a yes-or-no answer (hub step 4, "Rules for both roles", README, `.scratch/skills/collection-state.md`, routing cases if affected). Then tidy-docs, `bash scripts/sync-skills.sh`.
- Model: fork of the main session (small change in one skill, no open design question).
- Footprint: `skills/conversation/coordinate/SKILL.md`, README.md, `.scratch/skills/collection-state.md`.
- Depends on: none.
- Status: in progress.
- Commits:
- Times: started 04:49.
- Measurements:
