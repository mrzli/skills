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
- Status: integrated
- Commits: 70ac735, 396ff83, ebe73d9
- Times: implementer run 2m 23s; integrated 2026-12-01
- Measurements: Opus; no restarts or takeovers; review by a fresh Opus agent: 0 blocking, 0 major, 2 minor (1 fixed, 1 left open as a question), 2 nits (1 fixed, 1 kept); 1 fix round; 83k tokens. Open question: whether the review waits for the user after stating its search roots.

## 2. Portfolio scope in review-architecture

- Decision: Extend the cross-repository scope from item 1 so that, when the user explicitly asks, such as "review the architecture across all my projects", the review covers the whole workspace instead of looking outward from one anchor project. Same steps, wider scope: it finds overlaps between any of the projects, not only those shared with the current one, and recommends which shared libraries the projects should have, including new ones. The anchored review stays the default. The workspace roots and the "state where it will search" rule from item 1 apply unchanged. Update the description and routing cases to cover portfolio requests; run tidy-docs and `bash scripts/sync-skills.sh` as AGENTS.md requires.
  - Model: Sonnet, because it extends wording that item 1 settles, with no design question open.
- Footprint: review-architecture SKILL.md; `.scratch/skills/routing-cases.tsv`; tidy-docs edits.
- Depends on: 1
- Status: integrated; repository-wide tidy-docs pass found nothing to change
- Commits: b7cc666, 88f28d2, 5b4ee0b
- Times: implementer run 1m 15s; integrated 2026-12-01
- Measurements: Sonnet; no restarts or takeovers; first review (fresh Opus): 0 blocking, 1 major, 3 minor, 1 nit; implementer fixed the major on Sonnet instead of Opus, so the main session ran a second Opus review: 0 blocking, 0 major, 1 minor, 1 nit, both applied as suggested in 5b4ee0b; 67k tokens. Implementer skipped the repository-wide tidy-docs pass.

## 3. No default search roots in review-architecture

- Decision: In "Review across repositories" of `skills/engineering/investigation/review-architecture/SKILL.md`, remove the default search root (the folder containing the current project's repository), in both the anchored and the whole-workspace scope. The user names the roots explicitly, because the user's related projects usually do not live in the current project's parent folder. When the user has not named roots, ask for them when the user can answer; otherwise, such as in a background agent, stop and report that the roots are needed. This replaces the rule to state the roots before searching. Name the searched roots in the report's limitations instead (main session's choice). Keep the rule to skip third-party clones. Update routing cases or the trial row in `.scratch/skills/collection-state.md` if they mention the default root. Run tidy-docs and `bash scripts/sync-skills.sh` as AGENTS.md requires.
  - Model: fork of the main session, because it is a few lines in one unit with no open design question.
- Footprint: review-architecture SKILL.md; possibly `.scratch/skills/collection-state.md`, `.scratch/skills/routing-cases.tsv`.
- Depends on: 1, 2
- Status: integrated
- Commits: 6243c29, plus the review fix
- Times: fork run 38s; review about 2 min; integrated 2026-12-01
- Measurements: fork on the session model; no restarts; review (fresh Opus): 0 blocking, 0 major, 0 minor, 1 nit, applied as suggested; 107k tokens; tidy-docs grep found nothing else to change.
