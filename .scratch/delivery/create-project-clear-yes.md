# Queue: only a clear yes to the final summary creates a project

Source: a rule the user approved in the hub session's window on 2026-12-22, passed on by the hub. In a real run, the agent showed the summary, the user wanted another name, and the agent wrote that naming one would count as the OK. It then created the project without showing the updated summary. The user objected.

## 1. Rule out other answers as the confirmation

- Decision: in `skills/engineering/workflow/create-project/SKILL.md`, "Confirm the plan": only a clear yes to the complete, final summary allows creating anything. An answer to another question, such as the choice of the name, never counts as that yes, and the agent does not offer it as a shortcut. State it in one or two sentences where the skill asks for the confirmation, and fold it into the existing text rather than repeat what that already says about updating the list and asking again. It holds for the confirmation of a changed plan too.
- Then follow AGENTS.md for a skill change: `writing-skills`, `writing-text`, and `tidy-docs` over the entire repository.
- Model: Sonnet (a small edit, but the wording pass over the repository's rules needs judgment). Review on Opus.
- Footprint: create-project's SKILL.md, and any Markdown that tidy-docs finds needs an edit.
- Depends on: none.
- Status: integrated on branch `create-project-clear-yes`.
- Commits: 53529f1, 148780f.
- Times: started 2026-12-22 13:53, integrated 2026-12-22 13:55, 2 min since 2026-12-22 13:53.
- Measurements: Sonnet 5.6, no restarts, 152k tokens; first run of the checks passed; Opus 5.6 review: 0 blocking, 0 major, 1 minor (applied exactly by the implementer), 1 nit (left), 1 fix round.
