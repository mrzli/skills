---
name: guide
description: Help choose the next activity or skill from the user's situation. Use when the user asks where to start, what to do next, or how to use the skills, rather than asking to execute an already chosen task.
---

Recommend a useful next step without requiring the user to understand the skill catalog first. Use the supplied situation, or the current conversation if none is supplied. Guidance alone does not start implementation or a delivery workflow.

## Understand where the user is

Identify the desired outcome, what is already settled or completed, and what currently prevents progress. Use relevant conversation and existing project artifacts before asking the user to repeat information. Inspect only enough context to choose the next activity. A routing question does not require a full codebase review.

For a new project with no repository or technical choices yet, explain the next activity in ordinary language. A conversation may be enough before any skill applies. If a missing distinction would change the recommendation, ask one focused question, offering concrete possibilities when helpful.

## Choose the next activity

Use the map below as a starting point. Read the recommended skill before describing its behavior or invoking it, and check its availability in the current environment. If it is unavailable, explain the activity directly and make the limitation clear.

| Situation | Skill |
| --- | --- |
| Create a new project repository from the project template | `create-project` |
| Answer a concrete unknown with evidence or an experiment | `investigate` |
| Choose a technical approach or resolve design tradeoffs | `design` |
| Assess an existing change before proceeding | `review-code` |
| Diagnose and repair unexpected behavior | `fix-bug` |
| Reduce a measured performance cost, such as latency or frame time | `optimize` |
| Improve selected code structure while preserving behavior | `refactor` |
| Implement any requested change, one or many, in the background while the discussion continues | `queue-work` |
| Try changes out quickly without the usual process, started by the user with `/quick` | `quick` |
| Find structural problems worth addressing in existing code, or code worth sharing with other projects | `review-architecture` |
| Take a brief look over the whole project for what is missing or could be improved | `review-project` |
| Improve the development process after observed friction | `improve-workflow` |
| Review the skill collection or compare it with external skill repositories | `maintain-skills` |
| Name or define a project concept so it is used consistently | `glossary` |
| Tidy documentation for consistency or outdated content | `tidy-docs` |
| Write or edit text, an `AGENTS.md` file, or a skill | `writing-text`, `writing-agents`, `writing-skills` |

Neighboring skills are easy to confuse:

- An interface, data shape, or module boundary belongs to `design`, even when it feels like a product question. `interrogate` stress-tests a decision the user has already proposed.
- Explaining how existing code works belongs to `clarify`. Finding out something nobody has established yet, such as why the code behaves a certain way, belongs to `investigate`.
- Fixing a bug whose cause is unknown or only guessed belongs to `fix-bug`.
  - A bug whose cause the user or the report states as fact goes straight to `queue-work`.
  - Diagnosing a bug without fixing it belongs to `investigate`.
- In the main session, `fix-bug` diagnoses in the foreground and then queues the repair through `queue-work`, as `refactor` does with its execution and `optimize` with its measured attempts. An agreed fix, refactoring, or performance change in an ongoing discussion goes straight to `queue-work`.
- What a whole project is missing, or how to improve it, belongs to `review-project`.
  - What to do next stays with `guide`.
  - What is left of the current work stays with `recap`.
  - A question only about the structure of the code stays with `review-architecture`.
- Where the current work or discussion stands, including its decisions and status, belongs to `recap`.
  - Only what waits on the user belongs to `recap`, or to `pending` when the user calls it by name.
  - Only the progress of queued work, with item times and estimates, belongs to `recap`, or to `progress` when the user calls it by name.
- Restating the user's goal from their own words belongs to `restate`, not `recap`.
- Continuing in another session, or passing agreed work to a session in another repository, belongs to `handoff`. Getting back into a project after a break belongs to `warmup`.
  - Running one effort across independent repositories that each have a live session, from the session that started it, which messages the others, belongs to `coordinate` instead. A repository without a live session still gets a `handoff`.
- Discussing one topic in its own session and bringing the result back belongs to `spawn`, `yield`, and `collect`. `spawn` is the user's to start, since it is user-invoked. Otherwise, `handoff` covers the separate session.
- `queue-work` is the default for every implementation request from the user, including a single change or a passed-in handoff. It implements in the background, so the user keeps deciding items. `implement` builds one change when another skill or an agent delegated the work uses it, and when the user names it or asks for the work here and now.
- Trying changes out quickly, without the usual process, is `quick`. It is the user's to start, since it is user-invoked, so when they ask for quick mode in plain words, tell them to type `/quick` (`$quick` in Codex). While the mode is on, implementation requests belong to `quick`, not `queue-work` or `implement`.

Choose the activity that resolves the immediate obstacle. Evidence gathering precedes decisions that depend on it. Settled decisions do not need another interview. A small, clear change can go straight to `queue-work` without a separate design.

`guide` recommends a route and does not carry out the work. Recommend a conversation or explanation when no specialized workflow is needed. Sustained learning may fit `teach` if available.

## Make the recommendation usable

Lead with one recommended next step, why it fits, and what the user should get from it. Provide a copyable invocation tailored to their situation, in the syntax of the agent in use, such as `/design Choose how the chart caches bars between zoom levels` in Claude Code or `$design Choose how the chart caches bars between zoom levels` in Codex. Refer to existing artifacts when relevant rather than making the user restate their contents.

Keep the answer short. Show a longer route or alternatives only when the user asks or when a meaningful choice needs explanation. Treat any route as adaptable, not a mandatory sequence.

Finish once the user knows what to do next. When the user has also asked you to proceed, use the chosen skill within that authorization. Otherwise leave the example ready for them to invoke. Recommending a skill does not grant additional permissions or require creating a tracking document.
