# Queue: checks for review-code

Source: `/tmp/handoff-skills-from-nereus-review-checklist.md`, discussed with the user on 2026-12-28.

## 1. Add a list of checks to review-code

- Status: integrated
- Depends on: nothing
- Model: middle tier (Sonnet), since moving the overlapping text between two files needs judgment, and the decision leaves no design question open. Review on Opus.
- Footprint: `skills/engineering/delivery/review-code/` (`SKILL.md`, new `checks.md`), the compatibility fallbacks in `implement` and `design`, `.scratch/skills/collection-state.md`, `.scratch/skills/routing-cases.tsv`, possibly `README.md`.
- Times: started 2026-12-28 22:38, integrated 2026-12-28 22:46, 8 min since 2026-12-28 22:38. Implementer run time about 4 min.
- Commits: `7029181`, `03a6eaa`, `cb8a63d`, `e3bb5d5`, `aa6d901`
- Measurements: implementer Sonnet 5.6, no restarts, stalls, or takeovers. Review by Opus 5.6: 0 blocking, 1 major, 3 minor, 2 nits. The major finding (the note about lost saved data could fail to reach the user) was fixed on Sonnet 5.6, with one sentence added by the main agent. The Opus review of that fix found no blocking or major finding, 1 minor in `quick`, which predates the change and went to the user as a question, and 1 nit, applied. First run of the required checks passed. About 192,000 implementer tokens.

Decision:

- A separate `checks.md` beside `SKILL.md`. Every review reads it after the diff and uses the entries that fit the change, as `writing-text` does with `tells.md`.
- Six entries, each a general question, when it applies, and one or two short examples from the handoff: repeated code, not only the normal case, outdated texts, everywhere it is used, older data, tests that sometimes fail.
- Repeated code: search the rest of the project, only for what the change adds.
- Older data:
  - Where the project or the user says it keeps compatibility, such as in production, a change that cannot read old data is a finding.
  - Otherwise, code that handles old forms is itself a finding, with removal recommended, and the reviewer never asks for such code.
  - When real saved data would be lost and the project has not said that is fine, the report notes it in one ungraded line, so the user can drop the data or have it converted once, outside the program.
- Overlapping parts of `SKILL.md` move into the list instead of staying in both.
- Each finding that came from an entry names the entry.
- New entries need a real mistake behind them. Entries that never lead to findings are removed. This is recorded as a trial in `collection-state.md`.
- Only `review-code` gets a list for now.
- The fallbacks in `implement` and `design` that keep a compatible form for persisted data follow the same default as the older data entry.
