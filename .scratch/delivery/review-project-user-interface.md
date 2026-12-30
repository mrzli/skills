# Queue: user interface area in review-project

From a handoff by nereus, passed in by the user on 2026-12-30. In nereus, one page marked what is chosen in a different color than every other page, and the user asked whether a project review should catch this.

## 1. Add the user interface to the areas review-project looks at

- Decision: change `skills/engineering/investigation/review-project/SKILL.md` in two places.
  - "Look at each area": add the user interface, for projects that have one, after the product. Keep it short. It covers:
    - Consistency: the same color, word, and control always mean the same thing, and the same thing always looks and is named the same (second half approved by the user on 2026-12-30, after the review).
    - Accessibility: keyboard use, contrast, and screen readers.
    - States: empty, loading, error, and very long or very many entries.
    - Feedback and safety: the user sees that something worked, and can undo it or is asked first.
    - Window sizes: narrow, low, and very large.
    - First use: a newcomer understands what to do.
  - "Report": when no skill fits a point, say so instead of naming one, since no skill reviews a user interface.
- The `guide` skill and the skill's description speak of the whole project and list no areas, so they still fit and stay unchanged. The `README.md` row says that a skill is named for each point, so it gets "if one fits", from the review. Routing does not change, so no routing cases.
- Also part of the change: the steps for skill changes in `AGENTS.md`. The main agent has the `tidy-docs` step run by a separate agent after the change.
- Implementer: a background fork, since this is a few lines in one file with no open design question.
- Footprint: that `SKILL.md`, and whatever the `tidy-docs` run finds.
- Depends on: nothing.
- Status: integrated.
- Commits: dc7ab86, 742139c and a359e13 (review nits).
- Times: started 2026-12-30 15:30, integrated 2026-12-30 15:31. Fork run 16 s, review 18 s.
- Measurements: implementer a fork on Opus 5.6, 81k tokens, no restarts, required checks passed on the first run. Review by a fresh Opus 5.6 agent (54k tokens): 0 blocking, 0 major, 0 minor, 2 nits, both applied exactly as suggested, the second after the user approved it. The `tidy-docs` run by a Sonnet 5.6 agent made no edits.
