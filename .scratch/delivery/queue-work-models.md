# Queue: queue-work's models for fixes and reviews

Source: the user's approval on 2026-12-21, after a review of which models the skills use now that Opus 5.6 and Sonnet 5.6 are out. The two items share a file and one agent. Item 3 was approved afterward, on the same day.

## 1. Name the most capable tier's model

- Decision: in `skills/engineering/workflow/queue-work/SKILL.md`, make clear that "the most capable model" means the most capable tier's model, Opus in Claude Code, for implementers, reviews, and fixes alike. A costlier model, such as Fable, runs only when the user names it. State it once, where the tiers are defined, and correct the sentence that says the review model is "the most capable model available". Keep the fallback to the session's model when the tool offers no choice. Do not name version numbers.
- Model: a fork of this session (a few lines, decision fully specified).
- Footprint: queue-work's SKILL.md.
- Depends on: none.
- Status: integrated on branch `queue-work-models`.
- Commits: 3a0c283, 7ce7278 (review fix).
- Times: started 2026-12-21 23:09, integrated 2026-12-21 23:11, 2 min since 2026-12-21 23:09 (both items together).
- Measurements: fork (Opus), no restarts, 207k tokens for both items; Opus review of both: 0 blocking, 0 major, 0 minor, 1 nit, applied exactly.

## 2. Trial: fix major findings on the middle tier

- Decision: in queue-work's `SKILL.md` and `worktree-agent.md`, as a trial marked for clean removal like the existing one:
  - A major finding on an item implemented on the cheapest or middle tier is fixed on the middle tier: by the implementer resumed when it is on that tier, otherwise by a fresh middle-tier agent. When the item also has a blocking finding, one agent on the most capable model fixes both.
  - Unchanged: blocking findings are fixed on the most capable model, and so are major findings on items that a fork or the most capable tier implemented.
  - The most capable model always reviews the fix of a blocking or major finding, as now.
  - If a blocking or major finding remains after a middle-tier fix, the most capable model fixes it. If one still remains after that, the existing rule on redoing the item applies.
  - The item's measurements line records the model that fixed each major finding and whether the fix's review found a blocking or major finding.
  - Update every other sentence in both files that says major fixes run on the most capable model, including the reason `worktree-agent.md` gives for leaving such findings unfixed. The implementer still leaves them for the main agent.
  - Add a row to "Open trials" in `.scratch/skills/collection-state.md`, dated 12-21. Reason: Sonnet 5.6 scores above Opus 5.5 on Anthropic's FrontierCode (52.1% against 47.3%), at half of Opus's price per token. Keep if, over about ten such fixes, the reviews of the fixes rarely find a blocking or major finding. Revise or revert if they do so often, or fixes need more rounds than before.
- Model: the same fork as item 1.
- Footprint: queue-work's SKILL.md and worktree-agent.md, .scratch/skills/collection-state.md.
- Depends on: 1.
- Status: integrated on branch `queue-work-models`.
- Commits: daddb63, 7ce7278 (review fix).
- Times: started 2026-12-21 23:09, integrated 2026-12-21 23:11, 2 min since 2026-12-21 23:09 (both items together).
- Measurements: as item 1; Opus review: 0 blocking, 1 major (a fresh middle-tier fixer was not told the review model), applied exactly by the main session on Opus, re-reviewed on Opus: resolved, nothing new. Reviews 63k tokens before the re-review.

## 3. Restart the trial of middle-tier reviews

- Decision: restart the trial of middle-tier reviews of cheapest-tier items for Sonnet 5.6:
  - In queue-work's `SKILL.md`, the most capable model also reviews every cheapest-tier item while the trial runs, not only the first two of each queue. The middle tier still reviews each one first.
  - The item's measurements line gives each review's model with its version, such as Sonnet 5.6, so results of different versions are not mixed. The rest of what it records stays.
  - When the most capable review finds a blocking or major finding that the middle-tier review missed, the main agent tells the user in the item's report that this ends the trial.
  - In `.scratch/skills/collection-state.md`, split the trial out of its row, which also covers review sizing and re-reviews. The sizing and re-review part keeps its row, date, and matching criteria. The restarted trial gets its own row, dated 12-21, with the earlier result: under Sonnet 5.5, in at least 3 of 22 compared items the Opus review found a blocking or major finding the Sonnet review missed (mrzli.github.io `how-i-work-restructure`, trading-lab `file-unit` and `index-holding-layout`). Keep if ten compared items reviewed by Sonnet 5.6, across all projects, have no such miss: then drop the extra review, so the middle tier alone reviews cheapest-tier items. Revise on the first such miss: end the trial, so the most capable model reviews these items.
  - Items on the middle or most capable tier, forks, and reviews of fixes are unaffected.
- Model: a fork of this session (a few lines, decision fully specified).
- Footprint: queue-work's SKILL.md, .scratch/skills/collection-state.md.
- Depends on: 2.
- Status: integrated on branch `queue-work-models`.
- Commits: 04417d8, d1a57c5 (review fixes).
- Times: started 2026-12-21 23:16, integrated 2026-12-21 23:17, 1 min since 2026-12-21 23:16.
- Measurements: fork (Opus), no restarts, 222k tokens; Opus review: 0 blocking, 0 major, 2 minor, 0 nits, applied exactly by the main session.
