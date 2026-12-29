# Queue: keep routing tests from acting outside their run

Branch `routing-test-isolation`. From a handoff by the project-template session, passed in by the user on 2026-12-29.

## 1. Give routing test sessions only tools that cannot act outside

Status: integrated. Depends on: none. Started 2026-12-29 11:04, integrated 2026-12-29 11:09, 5 min since 2026-12-29 11:04. Commits `5677d1d`, `2333c30`, `004f896`.

Cause, confirmed in the logs: `run_case` in `routing-test.sh` blocks only `Edit`, `Write`, and `NotebookEdit`, and `dontAsk` mode lets `SendMessage` through. On 2026-12-29 a `coordinate` case sent work to three of the user's live sessions and claimed the user's approval. The offered tools also included `RemoteTrigger`, `CronCreate`, `PushNotification`, `SavePlugin`, `Workflow`, and Claude Docs tools that create, update, or delete.

Decision:

- Replace the list of blocked tools with a list of allowed ones, so a tool that Claude Code adds later is blocked by default. Claude Code documents both flags: `--tools` restricts the built-in tools and `--disallowedTools "mcp__*"` removes every MCP tool (https://code.claude.com/docs/en/cli-reference.md).
- Allow only what a session needs to look at the project and load skills: `Bash`, `Read`, `Skill`, `ToolSearch`, `WebSearch`, and `WebFetch`. `dontAsk` mode stays, and denies Bash commands that are not read-only. No `Agent`, no messaging, no scheduling, no notifications.
- Update the usage text, the `maintain-skills` text on what a run can do, and the test `test_claude_passes_disallowed_tools_as_separate_arguments`.
- Codex runs use `-s read-only`. Check in its documentation whether that also covers MCP servers and other tools that act outside, and report the answer without changing Codex runs.

Acceptance: in a real run, the init event offers none of the tools named above, and the `coordinate` cases still load the expected skill.

## Models

Sonnet: a contained repair with a confirmed cause and settled design, but a mistake would reach the user's other sessions. Review on Opus.

## Measurements

- 1: Sonnet, 115,476 tokens, 316 s. No restarts, stalls, or takeovers. First check run passed. Review on Opus, about 1.5 min over two passes: 0 blocking, 0 major, 3 minor, 2 nits, 1 fix round.
