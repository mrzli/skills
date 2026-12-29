# Queue: maintain-skills source list

Branch `maintain-skills-sources`, from master `96b786b`.

## 1. Let maintain-skills propose changes to its source list

Status: integrated

Decision, agreed with the user on 2026-12-29. Two topics stay separate: changes to the list of sources (`references/sources.md`), and changes to our skills based on those sources. Approving one does not approve the other.

- Source search: only when the user asks for an in-depth external comparison, look for new sources and propose at most three additions. Call it a "source search", distinct from the in-depth text review. Routine reviews use the list as it is.
- Source bar: the author uses the skills in real work, they are maintained, and they cover the user's activities. Stars and curated lists can lead to a source but do not qualify it.
- Pruning: any review that looks at the sources may propose removing one, such as one that is abandoned, has drifted from the user's activities, or gave nothing useful over several reviews. No source search is needed for that.
- Confirmation: never add, remove, or update an entry, including its directories in scope, without the user's confirmation. First list exactly what would be added, removed, or updated, with the reasoning for each, and change only what the user confirms.
- Adoption bar, for ideas from any source: each addresses a problem observed in the user's work, or is a small trial with a signal for keeping it. The review also says what it rejected and why.
- Out of scope: do not add any source now, and do not name candidate sources anywhere in the repository. The user will run `maintain-skills` afterward to see what it proposes by itself.

Footprint: `skills/engineering/workflow/maintain-skills/` (`SKILL.md`, `references/sources.md`), `README.md`, `skills/engineering/workflow/guide/SKILL.md`, `.scratch/skills/routing-cases.tsv`.

Depends on: none

Model: a background fork, on the session's model (Opus 5.6), since it is a small change to one skill with no open design question.

Commits: `ab216d5`, `80627a0`

Times: started 2026-12-29 08:41, integrated 2026-12-29 08:43, 2 min. Implementer run 63 s, review 26 s.

Measurements: fork on Opus 5.6, 129,778 tokens. No restarts, stalls, or takeovers. First check run passed. Review on Opus, 60,310 tokens: 0 blocking, 0 major, 1 minor, 2 nits, fixed in 1 round exactly as suggested by the main session.
