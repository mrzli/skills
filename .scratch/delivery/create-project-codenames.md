# Queue: codenames for new projects in create-project

Source: a change the user agreed to in the hub session's window on 2026-12-22, passed on by the hub, together with two of the hub's own suggestions from the first real run of the confirmation step.

## 1. Suggest codenames, and settle the name before the summary

- Decision: in `skills/engineering/workflow/create-project/`:
  - `references/codenames.md` holds the user's list, already copied in with this commit. Keep its names and groups as they are. The user may expand it later. The groups are only for reading: do not tie them to kinds of projects, which the user left out on purpose.
  - When the user has no name in mind, the skill suggests about three codenames from the list that are free, both as a folder under `~/projects/personal/<owner>/` and as a repository of that owner on GitHub. The user picks one or gives their own. This replaces suggesting a name from the project's purpose. Tell the user that a codename says nothing about the project, so its real title can be chosen later.
  - A script, `scripts/suggest-codenames.sh <owner-folder> [count]`, does the picking and checking, so the agent need not read the list: it picks at random from the list, leaves out names already used as a folder there or as a repository of the GitHub owner, whose name is the folder's, and prints the free ones, three by default. When it cannot check GitHub, it still prints names free as folders and says on standard error that GitHub was not checked, so the agent tells the user. It changes nothing. Cover it with tests in `scripts/tests/`, with a stand-in for `gh` and no network.
  - Added by the user in this session: the list holds examples, which will usually be enough, but the skill is not limited to them. When none suits the project, it may suggest another name, checked the same way, with the script checking given names too.
  - Settle the name with the user before the summary in "Confirm the plan". The summary never holds a placeholder or a name the user has not chosen. (The hub's suggestion: the user objected to a placeholder name in a summary.)
  - Ask a question that needs the user's own words in plain text. A question with a few set answers may use the tool's choice dialog, when it has one. (The hub's suggestion: the user wondered whether text questions were intended.)
- Then follow AGENTS.md for a skill change: `writing-skills`, `writing-text`, and `tidy-docs` over the entire repository.
- Model: Sonnet (one skill with a small script and tests, and a wording pass over the repository that needs judgment, with no design question open). Review on Opus.
- Footprint: create-project's folder, scripts/tests/, and any Markdown that tidy-docs finds needs an edit.
- Depends on: none.
- Status: integrated on branch `create-project-codenames`.
- Commits: b8eb8e8, 7fe851c.
- Times: started 2026-12-22 13:47, integrated 2026-12-22 13:53, 6 min since 2026-12-22 13:47.
- Measurements: Sonnet 5.6, no restarts, 177k tokens; first run of the checks passed; Opus 5.6 review: 0 blocking, 0 major, 0 minor, 2 nits, both applied by the main session on Opus.
