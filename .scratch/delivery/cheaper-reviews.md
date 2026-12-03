# Queue: cheaper queue-work reviews

Source: handoff from archon, `/tmp/handoff-skills-from-archon-cheaper-reviews.md`, approved by the user on 2026-12-04, from archon's investigation `.scratch/investigations/2026-12-04-model-usage-shift.md` (439 reviews used about 15% of Opus subagent tokens; reviews over 5M tokens used 32% of review tokens; re-reviews after a fix used 22%).

## 1. Size reviews, re-review only blocking or major fixes, trial middle-tier reviews of cheapest-tier items

Status: integrated on `cheaper-reviews`; awaiting the user's request to merge into `master`.

Implementer: Sonnet, because the change is rule text across two skill files whose wording must stay consistent with each other and with the user's global rules, with no design question left open. Review model: Opus.

Depends on: none.

Footprint: `skills/engineering/workflow/queue-work/SKILL.md`, `skills/engineering/workflow/queue-work/worktree-agent.md`, `.scratch/skills/collection-state.md` (Open trials table), plus whatever the repository's tidy-docs pass touches.

Decision:

1. Size each review to the change, in both files.
   - `SKILL.md`, "Integrate and report": the main agent briefs its `review-code` review by the item's size and risk. For a contained item, the reviewer reads the diff and the code it affects, without broad test reruns or experiments. A larger or riskier item gets a broader brief. Do not review a whole branch or item again when each of its commits was already reviewed and nothing changed between them, unless the per-commit reviews could not see an interaction between the commits.
   - `worktree-agent.md`, next to "Ask each reviewer to grade its findings": the same rule for the reviewers an implementer starts.
2. Re-review only fixes of blocking or major findings.
   - `SKILL.md`: replace "Review each fix on the review model as the user's rules for Git and checks say. Without such rules, review every fix. Always review the fix of a blocking or major finding, to decide whether the item must be redone." with: always review the fix of a blocking or major finding on the most capable model, to decide whether the item must be redone. A fix of minor findings or nits that applies the reviewer's suggestions exactly, and changes nothing else, needs no new review. Review any other fix on the review model.
   - `worktree-agent.md`: the same exemption for an implementer's own fix rounds.
3. Trial: middle-tier reviews of cheapest-tier items.
   - `SKILL.md`, where the review model is defined (the paragraph ending "never on a cheaper implementer's model") and the tier list line saying reviews run on the most capable tier: the review model for an item implemented on the cheapest tier (such as Haiku) is the middle tier (such as Sonnet), as a trial. The reviewer stays a different and stronger model than the implementer. Items implemented on the middle or most capable tier, forks, and fixes of blocking or major findings keep the most capable model. Mark the text as a trial so it can be removed cleanly.
   - Comparison: for the first two cheapest-tier items of each queue, the main agent also runs `review-code` on the most capable model over the same commits, and records both reviews' findings by severity in the item's measurements line, naming any finding the most capable review caught that the middle-tier review missed. Add this to the measurements bullet or next to the review model text, whichever reads better.
   - Record the trial as a new first row in the "Open trials" table of `.scratch/skills/collection-state.md`, in the style of the 11-24 tier row: change (handoff from archon, from the 2026-12-04 token investigation), since `12-04`, keep if: the comparison reviews find no blocking or major finding that the middle-tier reviews missed, over about ten compared items, and review tokens drop; revise or revert if: a comparison shows a missed blocking or major finding, or a cheapest-tier item later needs a fix for a problem its review should have caught.

Also, as this repository's `AGENTS.md` requires after a skill change: run the repository-local `tidy-docs` skill with its default scope, run `bash scripts/sync-skills.sh`, and check whether routing cases in `.scratch/skills/routing-cases.tsv` need adding or updating (the skill descriptions do not change, so likely none; say so).

Commits: 32aa002, f08384c, 46858a1; tidy-docs ddb8576; review-code alignment (from the tidy-docs pass's question) after it.

Times: started 00:42, implementer run 1m43s.

Measurements: Sonnet, no restarts or takeovers; review by fresh Opus agent: 0 blocking, 0 major, 2 minor, 2 nit, 1 fix round (exact suggestions, not re-reviewed); checks: sync-skills only, passed first run; 75K tokens; skipped tidy-docs, run separately on Opus (one list edit, review 1 nit left by suggestion). review-code alignment reviewed by Opus: 2 nits, wording nit applied.
