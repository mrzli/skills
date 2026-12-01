# Queue: make queue-work the default for implementation

Source: handoff from an archon session, `/tmp/handoff-skills-from-archon-queue-work-default.md`.
Branch: `queue-work-default`, base `7adaa059fe9b551c4c9b05ba76183a29c59ae6ab`; items 1 and 2 merged into master at b30471b on 2026-12-01. Items 3 and 4 on `queue-followups`, base b30471b.

## 1. Route implementation requests to queue-work by default

- Decision:
  - `queue-work` is the default skill for every implementation request from the user in the main conversation: a single change, a one-off request, a passed-in handoff, and a quick fix.
  - `implement` runs only when another skill calls it (a `queue-work` item, `fix-bug`, `refactor`, `optimize`), when a background agent uses it for its assigned work, or when the user names `implement` or asks for the work to be done here and now in the main conversation.
  - No exception for work that seems quick or small.
  - Edit: `implement` description and "Check the fit"; `queue-work` description and opening (and check its workflow reads well for one item handed over outside a discussion); `guide` routing table and comparison note; `README.md` queue-work bullet and skill table rows; any other reference to the old routing found by a repository-wide search.
  - Not in scope: whether `fix-bug` and `refactor` hand their execution to `queue-work` (open question for the user).
  - Also: the project's after-skill-change steps (tidy-docs, `scripts/sync-skills.sh`, routing cases in `.scratch/skills/routing-cases.tsv`, not run).
  - Model: Sonnet, wording across several skills that needs judgment at each place.
- Footprint: `skills/engineering/delivery/implement/SKILL.md`, `skills/engineering/workflow/queue-work/SKILL.md` (maybe `worktree-agent.md`), `skills/engineering/workflow/guide/SKILL.md`, `README.md`, other skills referencing `implement` routing, `.scratch/skills/routing-cases.tsv`.
- Depends on: none.
- Status: integrated, with one open major finding moved into item 2 (exclusion of bug, refactor, and performance work too broad).
- Commits: ee19277, ba5f6d8, c535bca.
- Times: started 01:27, integrated 01:32, 5 min; implementer run 57 s; fix run 77 s; reviews 86 s and 36 s.
- Measurements: model Sonnet; no restarts; did not run tidy-docs as required (manual check only); review (Opus, 86 s): 0 blocking, 3 major, 2 minor, 2 nit; fix round 1 on Opus (also did tidy-docs only partly); fix review: 0 blocking, 1 major, 1 minor, 1 nit.

## 2. fix-bug and refactor queue their execution

- Decision (user chose this on 2026-12-01):
  - In the main session, `fix-bug` diagnoses in the foreground, then hands the bounded repair to `queue-work` as one item, carrying the cause, expected behavior, reproduction, and constraints. `refactor` plans in the foreground (contracts, preservation constraints, baseline checks), then hands execution to `queue-work` the same way.
  - When `fix-bug` or `refactor` runs in an agent delegated the work, such as a `queue-work` implementer, it keeps using `implement`, so a queued item does not queue itself again.
  - The user's request to fix or refactor is agreement to the queued repair or execution; questions the diagnosis or plan raises are asked first, as now.
  - Their report and completion wording adapts: the item's report comes through `queue-work`'s integration.
  - `optimize` is not part of this decision.
  - Update `implement`, `queue-work` (including its exclusion of bug, refactor, and performance work from item 1, which stays as entry routing), `guide`, README, and routing cases where they describe this flow. Run tidy-docs and `scripts/sync-skills.sh`.
  - Also fixes the open findings of item 1's fix review: `queue-work`'s exclusion of bug, refactor, and performance work must cover only a direct request, not agreed or queued items of those kinds, whose agents run the matching skill; "a quick fix" in `queue-work`'s description must not overlap `fix-bug`; the unclear clause "which would call for the same check there" in `.scratch/skills/collection-state.md`.
  - Run the full tidy-docs pass with its default scope, which item 1 skipped.
  - Model: Opus, since the routing line between `fix-bug` and `queue-work` leaves design details open and it carries a major finding.
- Footprint: `skills/engineering/delivery/fix-bug/SKILL.md`, `skills/engineering/delivery/refactor/SKILL.md`, `implement`, `queue-work`, `worktree-agent.md`, `guide`, `README.md`, `.scratch/skills/routing-cases.tsv`, `.scratch/skills/collection-state.md`.
- Depends on: 1 (overlapping footprint).
- Status: integrated.
- Commits: 42726a1, 241b0d3, b30471b.
- Times: started 01:32, integrated 01:41, 9 min; implementer run 6 min 45 s including its own review and fix round.
- Measurements: model Opus; no restarts; reviewed by a fresh Opus agent inside the item: 0 blocking, 0 major, 3 minor, 4 nit; one fix round on Opus applying all as suggested; tidy-docs run in full.

## 3. repeated-steps.py reads only assistant and user records

- Source: handoff from a trading-app session, `/tmp/handoff-skills-from-trading-app-repeated-steps-blobs.md`.
- Decision:
  - In `skills/engineering/workflow/improve-workflow/scripts/repeated-steps.py`, `claude_commands` skips every record whose `type` is not `assistant` or `user`, right after parsing. Reason: `api-request-blob` records repeat earlier messages, have no `timestamp`, escape `--since`, and inflate counts (trading-app: `--since 2026-11-25` gave 20,495 commands before, 2,945 after).
  - Update the module docstring's description of what it reads.
  - Add a test with an `api-request-blob` record to `scripts/tests` and run `python3 -m unittest discover scripts/tests`.
  - Model: Opus, a bug fix (known cause and tried patch).
  - Measurements: model Opus; no restarts; first full test run passed; new test failed without the fix; reviewed by a fresh Opus agent inside the item: 0 blocking, 0 major, 0 minor, 1 nit; one fix round.
- Footprint: the script, its tests under `scripts/tests`, possibly `improve-workflow/SKILL.md`.
- Depends on: the user's go-ahead after items 1 and 2 are merged into master; the user asked to start it only then.
- Status: integrated.
- Commits: 0ae581c, 0dcd96b (rebased from e4b27ed, 2f9e6f0; tests rerun: 44 passed).
- Times: started 01:42, integrated 01:48, 6 min; implementer run 110 s including its own review.

## 4. queue-work helpers wait for their review agent by ending the turn

- Source: handoff from a trading-lab session, `/tmp/handoff-skills-from-trading-lab-review-waits.md` (evidence: trading-lab `.scratch/workflow/2026-12-01-review-waits.md` on branch `workflow-review-waits`).
- Decision:
  - In `skills/engineering/workflow/queue-work/worktree-agent.md`, under "Wait for long work so that each wait ends when the work does": a helper that started an agent, such as its reviewer, waits for it by ending its turn without a report when the tools resume it on that agent's end and give a separate call for the final report (in Claude Code, the agent's report arrives as a hand-back message and the helper reports with its own `SubagentHandback` call). It does not watch the agent's process or files.
  - Keep the protection of the "report only once ... has ended" rule (commit `13bdca8`): where ending the turn would send the report, the helper keeps waiting in the turn as now. The rule names the test: whether the tools give a separate call for the final report.
  - Remove "a review agent" from the background work to wait for with `Monitor` or a single ending command.
  - Unchanged: long checks in the foreground, `Monitor` or `tail --pid` for background commands, no `pgrep -f` on a pattern in the waiting command.
  - Judge later by rerunning the trading-lab counting script: waits with 3 or more waiting calls should fall from about a third to near none.
  - Model: Sonnet, agent-behavior wording that needs judgment.
- Footprint: `skills/engineering/workflow/queue-work/worktree-agent.md`, possibly `.scratch/skills/collection-state.md` (open trial).
- Depends on: 2 (overlapping footprint), and the user's go-ahead after items 1 and 2 are merged into master.
- Status: integrated.
- Commits: cff6414, 3031efc.
- Times: started 01:42, integrated 01:46, 4 min; implementer run 75 s including its own review.
- Measurements: model Sonnet; no restarts; worktree started at 7adaa05 instead of the base, implementer moved it; reviewed by a fresh Opus agent inside the item: 0 blocking, 0 major, 2 minor, 1 nit (kept); one fix round on Sonnet; tidy-docs run with no edits.
