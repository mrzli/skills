# Queue: the tidy-docs run that two skill changes missed

Source: the user, on 2026-12-22. The `queue-work` model changes (a556f64..b3fdc1d) and `create-project`'s confirmation step (b3fdc1d..d791843) were merged without loading `writing-skills` and `writing-text`, and without running `tidy-docs` over the whole repository, which AGENTS.md requires after every skill change.

## 1. Apply the writing skills and run tidy-docs

- Decision: apply `writing-skills` and `writing-text`, with its `tells.md`, to the text those two ranges changed and the sections around it. Then run `tidy-docs` with its default scope, the entire repository. Keep every rule, requirement, trial, and invocation setting as it is. A change of meaning is a question to report, not an edit.
- Model: Opus, a fresh agent (judgment across all skill text, where a wording change can alter a rule).
- Footprint: all Markdown in the repository.
- Depends on: none.
- Status: in progress.
- Times: started 2026-12-22 13:11.
