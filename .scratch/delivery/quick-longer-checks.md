# When quick mode may run longer checks

From a handoff the user passed in on 2026-12-24, written in the nereus repository, where the user stated the rule after a quick change took far too long.

## 1. Limit longer checks in `quick` to changes that do not work yet

Status: integrated

Started: 2026-12-24 22:28, integrated: 2026-12-24 22:29, 1 min in total (implementer 26 s, review 22 s)

Commits: c1dd8c3, 550a16f

Measurements: fork on Opus 5.6 (88,171 tokens), no restarts, stalls, or takeovers. Review on Opus (53,469 tokens): 0 blocking, 0 major, 2 minor, 0 nits, one fix round applying the suggestions exactly. First run of the required checks passed.

Decision:

- Once the user can see the result of the change, the limit of about 3 seconds of checks in "While on" holds.
- Longer checks are allowed only while the change does not work yet and they are needed to make it work, such as a test that shows what is wrong.
- Commits go to the branch the user is looking at, unless the user explicitly asks for something else. The batch's own branch in "Finish a batch in the background" stays as it is, since the user asks for that.
- Make the rest of the skill consistent with this, such as the mention of the time limit among the suspended rules. Keep the addition short. The description and invocation settings do not change.
- Not agreed, so not part of this item: saying that outdated tests are left for the end of the mode and noted, unless the change cannot work without them. The handoff's agent suggested it, not the user.

Footprint: `skills/engineering/delivery/quick/SKILL.md`, and `README.md` only if its summary of quick mode becomes wrong. No routing case, since only `/quick` starts the skill and its description does not change.

Depends on: nothing.

Model: a fork, on the session's model (Opus 5.6), for a few lines in one skill with no open design question. Review on Opus.
