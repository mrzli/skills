# Queue: create-project recovery steps

Update to the draft `create-project` skill on branch `create-project`, from the hub session coordinating the project-template effort.

## 1. Recovery steps for create's decided failure behavior

- Decision: in `skills/engineering/workflow/create-project/SKILL.md`, section "Create", replace "When it fails, report its output and fix the cause." and "Do not finish a half-made project by hand." with recovery steps by where `create` failed, as its output says:
  - In its checks, before it writes anything (the path exists, the owner folder is missing, the name is invalid, a layer or a required layer is missing, the template has uncommitted changes, or with the GitHub option, `gh` is not logged in or the repository exists): nothing changed. Fix the cause and run `create` again. Keep the existing missing-layer sentence. When the fix is the user's call, such as a taken name or an existing GitHub repository, ask the user.
  - While making the local project: `create` removes the unfinished folder. Fix the cause and run the same command again.
  - While creating the GitHub repository: the local project stays. Go on with filling and committing, and create the repository with project-template's `bin/dev repo create <path> --visibility <private|public> --description <text>` once the cause is fixed, before the push.
  - Report the failure's output to the user in each case.
  - Do not describe create's internal stages beyond what the agent needs to choose the step. The template's README stays the authority.
- Model: a fork of this session (a small change in one section). Review with `review-code` on the most capable model.
- Footprint: the skill's SKILL.md, section "Create".
- Depends on: none.
- Status: integrated.
- Commits: ad340de, bd36452 (review fixes, shared with item 2).
- Times: started 2026-12-19 16:59, integrated 2026-12-19 17:01, 2 minutes. Implementer run 22 s.
- Measurements: fork on this session's model (Opus 5.5), no restarts, stalls, or takeovers. Review (Opus, together with item 2): 0 blocking, 0 major, 2 minor, 2 nits, fixed in one round exactly as suggested, no escalation. No required checks apply. Tokens: implementer 125k, review 55k.

## 2. Remove create's --push

- Decision: `create` no longer has `--push`; its interface is `bin/dev create <path> --layers <layers> --description <text> [--repo private|public]`. In `skills/engineering/workflow/create-project/SKILL.md`, remove every mention of `create`'s `--push`, such as "Do not pass `--push`, since the push comes after the second commit." The skill's own push, `git push -u origin master` after the second commit is on `master`, stays as written.
- Model: a fork of this session (a small change in one section). Review with `review-code` on the most capable model, together with item 1 if both are ready.
- Footprint: the skill's SKILL.md, section "Create".
- Depends on: item 1 (same section).
- Status: integrated.
- Commits: 402aa73.
- Times: started 2026-12-19 17:00, integrated 2026-12-19 17:01, 1 minute. Run in the same fork after item 1, 17 s.
- Measurements: as item 1; the shared review had no finding on this commit.
