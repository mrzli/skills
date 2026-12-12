# Queue: global instructions path

Source: handoff from mrzli.github.io (fix the global instructions link in the README). Concurrency N = 8.

## 1. Point references to the global instructions at `.agents/AGENTS.md`

- Decision: Archon moved the user's global agent instructions from `data/home/.codex/AGENTS.md` to `data/home/.agents/AGENTS.md`; it deploys to `~/.agents/AGENTS.md`, and `~/.codex/AGENTS.md` and `~/.claude/CLAUDE.md` are symlinks to it.
  - `README.md` line 29: link becomes `https://github.com/mrzli/archon/blob/master/data/home/.agents/AGENTS.md`.
  - `.scratch/backlog.md` item 1: path becomes `~/projects/personal/mrzli/archon/data/home/.agents/AGENTS.md`.
  - `AGENTS.md` "User's rules": path becomes `/home/mrzli/projects/personal/mrzli/archon/data/home/.agents/AGENTS.md`, "deployed to `~/.agents/AGENTS.md`".
  - Leave `.scratch/skills/2026-12-01-text-review.md` alone: it records what that review read at the time.
  - Commits: README and backlog in one documentation commit; `AGENTS.md` (agent instructions) in its own commit.
  - Model: fork of the main session (small change, no design question).
- Footprint: `README.md`, `AGENTS.md`, `.scratch/backlog.md`.
- Depends on: none.
- Status: in progress.
- Commits: none yet.
- Times: started 2026-12-12 13:27.
- Measurements: fork on the session's model.
