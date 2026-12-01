# Queue: cross-repository architecture review

## 1. Cross-repository scope in review-architecture

- Decision: Add a cross-repository scope to `skills/engineering/investigation/review-architecture/SKILL.md`, a section of that skill, not a new skill.
  - Run from one project (the anchor). The review looks outward from the anchor: it finds the user's other projects in the workspace and looks for code and concepts the anchor shares with them, such as duplicated helpers, parallel types, or the same integration written twice. Each candidate is reported with evidence from both repositories.
  - Workspace discovery: default to the parent folder of the current repository. The user can ask for a wider search or name other roots. Before searching, the skill states where it will search (which roots), so the user can widen or narrow it.
  - Recommendations about organization: what goes into a shared library, where it lives, how projects depend on it, and whether extraction is worth it at all. Recommendations are not limited to existing projects: the review can recommend creating a new project or library to hold the extracted code.
  - Keep the "retain the current structure" option. Detailed library design goes to the `design` skill as the next step. Changes to other repositories go out as handoffs, as the user's rules for other repositories say.
  - Update the skill's description so routing picks it for cross-project or extraction-into-a-library requests.
  - Then, as AGENTS.md requires: run tidy-docs with its default scope, run `bash scripts/sync-skills.sh`, and add routing cases following maintain-skills (`.scratch/skills/routing-cases.tsv`).
  - Model: Opus, because wording a new review scope leaves design details open.
- Footprint: review-architecture SKILL.md; possibly guide/design skill mentions; `.scratch/skills/routing-cases.tsv`; tidy-docs edits.
- Depends on: none
- Status: agreed
- Commits:
- Times:
- Measurements:
