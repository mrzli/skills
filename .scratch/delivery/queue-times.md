# Queue: queue times from the clock

Source: handoff from `.meta`, `/tmp/handoff-skills-from-.meta-queue-times.md` (2026-12-04). Branch `queue-times`, base `088f69a`.

## 1. Read queue times from the clock in `queue-work`

Status: integrated.
Depends on: none.

Decision:

- Problem: in `.meta`'s sessions on 2026-12-03 and 2026-12-04, the main agent wrote guessed queue times (23:08 for 23:25, 00:41 for 00:58, 09:12 for 09:06, 13:00 for 21:24) and had to correct each in extra commits, once after pushing. Later estimates rest on these times.
- Add `skills/engineering/workflow/queue-work/scripts/queue-time.sh`, beside `finish-queue.sh` and in its style (`set -euo pipefail`, a `usage` text, `-h|--help`). It only prints and never edits the queue file, so it works with any project's plan format:
  - `queue-time.sh` prints the current local time as `YYYY-MM-DD HH:MM`, for an item's start or integration time.
  - `queue-time.sh SINCE`, where SINCE is a time in that form, prints the current time and the whole minutes since SINCE, such as `2026-12-04 03:40, 29 min since 2026-12-04 03:11`. The date makes it correct across midnight. Reject a SINCE that `date -d` cannot parse, or that lies in the future, with a message and exit status 1.
- In `SKILL.md`, "Keep a queue": add a rule that every time recorded in the queue (start, integration, minutes in all) is read from the clock at that moment, with `queue-time.sh` or `date`, and is never estimated or written from memory. Point to the script with a relative link, like the existing link to `finish-queue.sh`. Mention the script where "Run a batch" says to record each item's start time, if it reads better there than a repeat.
- Follow the repository's `AGENTS.md` for skill and script changes: run `tidy-docs` with its default scope, `bash scripts/sync-skills.sh`, and add or update routing cases as `maintain-skills` says (the skill's description does not change, so none may be needed: say so). Add a unittest in `scripts/tests` for `queue-time.sh` if one fits the existing tests' pattern, and run `python3 -m unittest discover scripts/tests`.
- Use the `writing-skills` skill for the `SKILL.md` change.
- Model: cheapest tier (Haiku): a contained script and a short rule in one skill, with the script's form settled here.

Footprint: `skills/engineering/workflow/queue-work/SKILL.md`, `skills/engineering/workflow/queue-work/scripts/queue-time.sh` (new), possibly `scripts/tests/`, `.scratch/skills/routing-cases.tsv`, and whatever `tidy-docs` touches.

Commits: df4d9bb, 42315ba, ccdc565, 43487b9.
Times: started 2026-12-04 03:11, integrated 2026-12-04 03:16, 5 min in all (read with queue-time.sh); implementer run 2m24s, fix run 25s.
Measurements: implementer Haiku, no restarts, stalls, or takeovers; first full check run passed (59 tests); implementer about 95k tokens, fix about 100k cumulative. Sonnet review (implementer-run): 0 blocking, 0 major, 2 minor, 1 nit; 1 fix round on Haiku. Opus review-code: 0 blocking, 0 major, 2 minor, 1 nit, about 64k tokens; it caught one minor Sonnet missed (integration step had no pointer to queue-time.sh). Its three suggestions applied exactly on Haiku in 43487b9, no further review.
