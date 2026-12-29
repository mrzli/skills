# Queue: in-depth reviews in maintain-skills

Branch `maintain-skills-in-depth`, from master `ab18d7a`.

## 1. An in-depth review also checks the sources

Status: integrated

Decision, confirmed by the user on 2026-12-29: an in-depth request keeps doing what the in-depth text review does today, and now also always does one more thing: it checks the listed sources and searches for new ones ("Explore sources" with a source search). It never asks which of the two is meant. Any in-depth request means both, including the argument `in-depth`, "in-depth review", and "in-depth comparison".

- The text review still replaces the `skill-usage.sh` count, as before.
- Every change to the source list (add, remove, update) still needs the user's explicit confirmation first.
- Everything else stays as it was: whatever asked the user before still asks, and whatever was automatic stays automatic.
- `source search` alone, or a request only for new sources, still runs only the external part.

Footprint: `skills/engineering/workflow/maintain-skills/SKILL.md`, `README.md`, `.scratch/skills/routing-cases.tsv` if a case needs it.

Depends on: none

Model: a background fork, on the session's model (Opus 5.6), since it is a small change to one skill with no open design question.

Commits: `97f3468`, `c42f187`

Times: started 2026-12-29 09:32, integrated 2026-12-29 09:33, 1 min since 2026-12-29 09:32. Implementer run 33 s.

Measurements: fork on Opus 5.6, 249,356 tokens. No restarts, stalls, or takeovers. First check run passed. Review on Opus: 0 blocking, 0 major, 1 minor, 1 nit, fixed in 1 round exactly as suggested by the main session.
