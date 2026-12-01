# Queue: apply the 2026-12-01 text review

Source: `.scratch/skills/2026-12-01-text-review.md` (item numbers below are that record's).
Branch: `text-review-2026-12-01`, base `24885a8`.
Each agent skips tidy-docs and `sync-skills.sh`; the main agent runs them once after all items are integrated, so parallel runs do not collide.

## 1. Delivery and queue-work fixes

- Decision: review items 7 (as recommended: `optimize` queues its attempt loop in the main session), 2, 3, 4, 8, 9, 10, 19, 20, 21, 22, 24, 27, 28, 30, plus a routing case for agreed performance work (`queue-work,!optimize`).
- Model: Opus, item 7 and item 2 leave design details open.
- Footprint: `implement`, `fix-bug`, `refactor`, `optimize`, `review-code`, `queue-work` with `worktree-agent.md`, `guide`, README, `.scratch/skills/routing-cases.tsv`, `.scratch/skills/collection-state.md` (default-queue trial row), `.scratch/backlog.md` (item 1 check).
- Depends on: none.
- Status: integrated.
- Commits: fd843a3..74ab124 (6 commits, rebased onto b6b72c1).
- Times: started 02:01, integrated 02:08, 7 min; implementer run 6 min including its own review.
- Measurements: model Opus; no restarts; reviewed by a fresh Opus agent inside the item: 0 blocking, 1 major, 2 minor, 3 nit; one fix round applying them as suggested. Backlog 1 check answered for queue-work only; interrogate still does not point to design.

## 2. Cross-session wording and checks

- Decision: review items 12, 14, 41, 42, 43, 44.
- Model: Sonnet, several skills with judgment at each place.
- Footprint: `warmup`, `collect`, `handoff`, `spawn`.
- Depends on: none.
- Status: integrated.
- Commits: bed2eb3..b6b72c1 (10 commits, rebased onto 270e46e; tests rerun: 44 passed).
- Times: started 02:01, integrated by 02:08 (time not taken); implementer run 52 s; blocking fix run 74 s on Opus; minor fix run 12 s.
- Measurements: model Sonnet; no restarts; skipped its own review despite the brief naming a review model; tests passed first run (44); main-agent review (Opus, 77 s, shared with item 3): 1 blocking, 0 major, 2 minor, 2 nit; blocking fix on Opus, reviewed (66 s): 0 blocking, 3 minor, 4 nit; minor fixes on Sonnet.

## 3. Conversation, docs, and teach wording

- Decision: review items 5, 15, 18, 32, 33, 34, 35, 36, 37, 38, 40.
- Model: Sonnet, several skills with judgment at each place.
- Footprint: `recap`, `glossary`, `interrogate`, `clarify`, `teach` format files, `writing-text/tells.md`, `writing-skills`.
- Depends on: none.
- Status: integrated.
- Commits: 8a0f441, 470258b, c76603f, 213f7ed, 270e46e.
- Times: started 02:01, integrated 02:08, 7 min; implementer run 53 s; fix run 11 s.
- Measurements: model Sonnet; no restarts; skipped its own review despite the brief naming a review model; main-agent review (Opus, 77 s, shared with item 2): 0 blocking, 0 major, 2 minor, 2 nit; one fix round on Sonnet.

## 4. Records, maintain-skills, and routing-test.sh

- Decision: review items 23, 25, 29, 31.
- Model: Haiku, contained edits and a one-line script fix with a test.
- Footprint: `.scratch/skills/collection-state.md` (8-items trial row and history pointers), `maintain-skills/SKILL.md:65`, `routing-test.sh`, `scripts/tests/test_routing_test.py`, `.scratch/skills/2026-11-02-text-review.md`, `.scratch/skills/2026-11-09-text-review.md`, `.scratch/backlog.md` item 1 pointers.
- Depends on: 1 (both edit `collection-state.md` and `backlog.md`).
- Status: integrated.
- Commits: 34ebd54..b795432 (5 commits, rebased onto 8c4ce97; tests rerun: 46 passed).
- Times: started 02:08; implementer run 84 s including its own review.
- Measurements: model Haiku; no restarts; tests passed first run (46); reviewed by a fresh Opus agent inside the item: 0 blocking, 0 major, 1 minor, 1 nit (kept); one fix round.

## 5. Tidy-docs and sync after all items

- Decision: run the repository-local `tidy-docs` skill with its default scope over the integrated branch, then `scripts/sync-skills.sh`, as AGENTS.md requires after skill changes.
- Model: Sonnet.
- Depends on: 1, 2, 3, 4.
- Status: integrated.
- Commits: c669ddd.
- Measurements: model Sonnet; one wording fix; `sync-skills.sh` made no tracked change; no review (one-line wording tweak with the same meaning).

## 6. Held-back review items

- Decision: review items 11, 17, 26, and 39, approved by the user after a check.
- Model: Sonnet, small edits across four skills with judgment at each place.
- Footprint: `fix-bug`, `queue-work` (description and tier list), `implement` (description, if it repeats the known-cause case), `teach`, `restate`, `.scratch/skills/routing-cases.tsv`.
- Depends on: 5.
- Status: integrated (commits 73cecd9..83392ff, 8 commits). Times: started 02:14.
- Follow-up: the review's major finding on the tier sentence went to the user, who decided that a cause stated as fact counts as known and a cause stated as a guess goes to `fix-bug`; fix on Opus (6fe2654) reviewed by a fresh Opus agent: 0 blocking, 0 major, 2 minor, 1 nit; minors applied as suggested in 83392ff; integrated 02:23; fix started 02:21.
- Measurements: model Sonnet; no restarts; reviewed by a fresh Opus agent inside the item: 0 blocking, 1 major (left open as required), 5 minor, 4 nit; one fix round on Sonnet (4 minor, 3 nit fixed).

## 7. Fork notes: decisions only from the fork that agreed them (review item 1)

- Decision: the main session takes an item's decision only from the note of the fork named in its source ID; a fork that changes a child's item gives it its own source ID and names the ID it replaces; `yield` carries what `collect` lists (agreed items, needed handoffs, durable decisions).
- Model: Opus, open design details (whether carrying unchanged child items is still needed).
- Footprint: `yield`, `collect`, possibly `skills/shared/scripts/agent-joins.sh` and its tests.
- Depends on: none (no overlap with item 6).
- Status: integrated (commits 89edd34, 7ac5f14, 5baa43d, rebased onto 83392ff), 02:26.
- Measurements: model Opus; no restarts; reviewed by a fresh Opus agent in 2 rounds: round 1 0 blocking, 2 major, 3 minor, 1 nit; round 2 1 minor, 1 nit; all fixed. Times: started 02:21.

## 8. Spawn and yield confirm in one line (review item 13)

- Status: integrated (8c85806, 573eae5). Model Haiku; reviewed by a fresh Opus agent: 1 major (fixed by Haiku, not re-reviewed); main agent's Opus check of the fix: 1 minor, 1 nit, applied as suggested in 573eae5.

## 9. A later session in a fork's tab is not the fork (review item 45)

- Decision: `yield` refuses when `AGENT_FORK_NAME` is set but the current session ID differs from the fork's recorded one; same guard for other commands where the same harm can happen; tests that fail without the fix.
- Model: Opus, a bug.
- Footprint: `skills/shared/scripts/agent-joins.sh`, `scripts/tests/test_agent_joins.py`, possibly `yield` and `spawn`.
- Status: integrated (e4acc66, f7035e2, 1d92b48), 03:19; implementer run 4 min including its own review (2 rounds: 0 blocking, 0 major, 4 minor, 4 nit; one nit left, older than the change).

## 10. Fork-tree ID in backlog source IDs (review item 49)

- Decision: when `collect` adds an agreed item to the backlog or queue, its source ID includes the fork tree's ID, as handoff file names already do, so items from different trees never match. Matching in `collect` uses the full ID. Remove the date-check stopgap once matching is exact, keeping handling for older entries without a tree ID.
- Model: Opus, changes a recorded ID format with open design details.
- Footprint: `collect`, `yield`, `queue-work` (source ID field), `skills/shared/scripts/agent-joins.sh`, `scripts/tests/test_agent_joins.py`.
- Depends on: 9 (same script and tests).
- Status: integrated (5a0a074, bf2143e), 03:22; started 03:19; implementer run 160 s including its own review (0 blocking, 0 major, 2 minor, 1 nit; all fixed as suggested).
