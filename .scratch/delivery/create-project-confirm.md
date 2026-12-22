# Queue: create-project confirms before it creates

Source: the user's request in the hub session's window on 2026-12-22, passed on by the hub. While starting a project with the skill, the user canceled its questions, because they could not tell whether they would be asked everything, what would be decided for them, or whether answering would already create something.

## 1. Confirm the plan before creating

- Decision: in `skills/engineering/workflow/create-project/SKILL.md`:
  - Requested by the user: after the answers and the choice of layers, and before anything is created, list what is about to be created and ask the user to confirm it or give more information. Nothing is created, locally or on GitHub, until they confirm. This also applies when the conversation or a handoff already settled every answer. When the user changes or adds something, update the list, show it again, and ask again.
  - Add this as its own section, "Confirm the plan", between "Pick the layers" and "Create". Move there the checks that "Create" makes before running `create` (reading the README parts again for the picked layers, the limits on path, name, and description, and the installed programs), so the user confirms a plan that can work. Keep their meaning, including asking about a misfit or a missing program.
  - The summary names: the project's name and folder; the description; the layers in plain words, with what each gives; the GitHub repository with its visibility and whether it is pushed, or that none is made; what goes into the starting files, in a line or two each; whether the filled files may go into `master` after review; what the agent chose itself rather than the user; and what stays open for later.
  - From the hub's suggestions: before the questions, say in one or two lines about how many there are, that a summary to confirm follows, and that answering creates nothing. With the question about the name, say it is hard to change later, because the folder, the GitHub repository, and the package names use it.
  - The confirmed summary is what allows creating the GitHub repository and pushing. Adjust the sentence in "Gather what the project needs" that gives this role to the answer, and keep asking again when the plan changes afterward.
  - Add the confirmation to the completion criteria only if it reads naturally there. Keep the rest unchanged apart from wording the change requires.
- Model: a fork of this session (one skill file, decision fully specified). Review with `review-code` on Opus.
- Footprint: create-project's SKILL.md.
- Depends on: none.
- Status: integrated on branch `create-project-confirm`.
- Commits: 4b573f3, ae0b054 (review fixes).
- Times: started 2026-12-22 13:08, integrated 2026-12-22 13:09, 1 min since 2026-12-22 13:08.
- Measurements: fork (Opus), no restarts, 235k tokens; Opus review: 0 blocking, 0 major, 2 minor, 1 nit, applied exactly by the main session.
