# Quick skill

From a handoff the user passed in on 2026-12-24, written in the nereus repository. The user approved the name and the behavior there.

## 1. Add the `quick` skill

Status: in progress

Started: 2026-12-24 07:01

Decision:

- New skill `quick` in `skills/engineering/delivery/quick/`, with `SKILL.md` and `agents/openai.yaml`. It is a mode for a stretch of work, not for one change, and works in any project.
- Description: it applies only when the user explicitly asks for it, such as "quick mode" or "experiment quickly without the usual checks". An agent never chooses it on its own to skip checks. A small or urgent change, or one the user waits on, is not such a request.
- Invocation: like the other skills that load from the user's words, so no `disable-model-invocation`, and `allow_implicit_invocation: true`. Open question to the user: whether only `/quick` should start it. If so, a new item adds the settings.
- Start:
  - Work on a branch for the experiments: continue on the open one, or create one when on the main branch. Never work on the main branch.
  - Work where the user sees the result at once, such as the main checkout their development server runs from, not a separate worktree.
- While on:
  - The main session makes each change itself, in the foreground. No background agents, queue, reviews, or documentation updates.
  - Run only checks that finish within about 3 seconds in total, such as compiling, the type check, lint, or a few unit tests. Skip longer ones. Measure once per project which checks fit, rather than guessing.
  - Commit each change separately, so each is easy to undo.
  - Keep responses short: what changed and what to look at.
  - It stays on for later requests in the session until the user ends it. When the user names another skill for one request, that skill runs for it and the mode stays on.
- End, when the user says so:
  - The user chooses to keep all of the changes, keep some, or discard them. Discarding is destructive, so confirm it.
  - What they keep gets the skipped work before it goes into the main branch: the project's full checks, an independent review, documentation, and missing tests.
- The skill says which of the user's and project's rules it suspends while on: choosing a skill and naming it for each request, handing implementation to background agents, the project's required checks beyond the time limit, reviews, and documentation updates. They apply again at the end.
- Still in force: asking before destructive steps and before merging or pushing, and the rules on secrets and private data. Other rules it does not name stay in force too.
- Neighbors: `queue-work` and `implement` say, in their descriptions and where their bodies claim or hand over every implementation request, that requests while quick mode is on belong to `quick`. The map and the neighboring-skills list in `guide` say when `quick` applies. Check `fix-bug`, `refactor`, and `optimize` for text that would send work to the queue while the mode is on, and settle that in one place, preferably in `quick`.
- README: a row in the Delivery table and a short mention where it describes how implementation requests are handled.
- Routing cases in `.scratch/skills/routing-cases.tsv`: explicit requests in plain words load `quick`. A small change, an urgent one, and one the user waits on load `queue-work` and not `quick`. An experiment to answer a question loads `investigate` and not `quick`. They run after the user installs the change.

Footprint: `skills/engineering/delivery/quick/`, `implement/SKILL.md`, `queue-work/SKILL.md`, `guide/SKILL.md`, `README.md`, `.scratch/skills/routing-cases.tsv`, the discovery links.

Depends on: nothing.

Model: the middle tier (Sonnet), for work across several skills that needs judgment at each place, with its design settled above. Review on the most capable tier (Opus).
