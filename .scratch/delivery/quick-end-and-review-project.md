# Thorough end for quick, and the review-project skill

From a handoff the user passed in on 2026-12-24, written in the nereus repository, where the user asked for both changes.

## 1. Add a thorough check to the end of `quick`

Status: integrated

Started: 2026-12-24 07:36

Decision:

- While on: keep a list of each shortcut taken, such as repeated code, a skipped test, or outdated documentation. Keep it in a file Git tracks, such as `.scratch/quick-changes.md`, so a later session finds it. Record the commit the mode started from there too. Commit each entry with the change that took the shortcut.
- The end also covers the user ending the mode in their own words, such as "let's move this to production". Such words do not replace the existing choice of what to keep when they leave it open, nor the approval to merge.
- After the user chose what to keep, and before the main branch, in this order:
  1. Clean up: go through the list and through the kept code itself, for repetition, code in the wrong place, and names that no longer fit.
  2. Add the missing tests, update the documentation, and run the project's full checks.
  3. Have all kept changes reviewed independently together, as one change, because many small changes can each look fine and still add up to a poor design. The review covers design and repetition as well as correctness, with a broad brief, not the short one for small, low-risk changes.
- Remove the list once everything in it is done. Drop entries that belong only to discarded changes.
- Keep the skill short. Its description and invocation settings do not change.

Footprint: `skills/engineering/delivery/quick/SKILL.md`. The README's mention of quick stays true. No routing case, since only `/quick` starts the skill and its description does not change.

Depends on: nothing.

Model: a fork, on the session's model (Opus 5.6), for a few lines in one skill. Review on Opus.

Commits: 1588c37, 14e5eb4, c371895, and the fix of the last nit after them.

Integrated: 2026-12-24 07:38, 2 min since 2026-12-24 07:36. Implementer's run time: 55 s over three runs.

Measurements: a fork on Opus 5.6, about 105k tokens with the inherited context, no restarts. Opus reviews: 0 blocking, 1 major (a later session would find the list but not the End steps), 2 minor, 2 nits, in 2 fix rounds, all resolved. The major finding was fixed on Opus 5.6, and its review found nothing blocking or major. No automated checks apply to skill text.

## 2. Add the `review-project` skill

Status: integrated. Its routing cases run after the user installs the change

Started: 2026-12-24 07:36

Decision:

- New skill in `skills/engineering/investigation/review-project/`, with `SKILL.md` and `agents/openai.yaml`.
- It loads from the user's plain words, because the request makes the situation recognizable and the user often dictates. Set the invocation as the sibling `review-architecture` does.
- The description covers a brief look over the whole project that answers "what did I forget?", "what are we forgetting?", "what is missing?", and "how can we improve this project?". It keeps the skill apart from `guide` (what to do next), `recap` (what is left of the current work), and `review-architecture` (only the structure of the code).
- Behavior:
  - Read the backlog and earlier decisions first. Leave out what is already planned, decided, or rejected.
  - Look briefly at each area: the product itself, including missing or weak features, the code and its structure, tests, performance, security, dependencies and licenses, documentation, and how the work is done.
  - Look for what is missing as well as what is wrong.
  - Stay broad and shallow. The skills it names do the deep work.
  - Report a short ranked list, with evidence for each point and the skill that would follow it up, such as `review-architecture` for structure or `optimize` for speed. Say which areas look fine and which were not examined.
  - Only suggest. Change nothing, which includes saving no record unless the user asks for one.
- Neighbors: a row in the map in `guide`, and a line in its list of easily confused skills. `review-architecture` points to `review-project` for questions wider than structure.
- README: a row in the Investigation table.
- Routing cases: plain-words requests that load `review-project`, and near-misses that load `guide`, `recap`, and `review-architecture` instead. They run after the user installs the change.
- A row under "Open trials" in `.scratch/skills/collection-state.md`, with the signals for keeping and revising it.

Footprint: `skills/engineering/investigation/review-project/`, `review-architecture/SKILL.md`, `guide/SKILL.md`, `README.md`, `.scratch/skills/routing-cases.tsv`, `.scratch/skills/collection-state.md`, the discovery links.

Depends on: nothing.

Model: the middle tier (Sonnet), for work across several skills with its design settled above. Review on Opus.

Commits: aeb949c.

Integrated: 2026-12-24 07:39, 3 min since 2026-12-24 07:36. Implementer's run time: 2 min 4 s.

Measurements: Sonnet 5.6 implementer, about 161k tokens, no restarts. Opus 5.6 review: 0 blocking, 0 major, 0 minor, 1 nit, in 1 fix round, resolved. First run of the checks passed.
