# Agent Skills

These are the skills I use every day with Claude Code and Codex. The largest group covers software engineering, from design through implementation and review. The rest help with conversations, documentation, and learning.

The skills are written to work together. Each one does one job and names the skill to use next when the work calls for it.

## Installation

To install the skills, clone the repository and run the sync script with `--user`. It links each skill into the directories the agents read, `~/.claude/skills` for Claude Code and `~/.agents/skills` for Codex:

```bash
git clone https://github.com/mrzli/skills.git
cd skills
bash scripts/sync-skills.sh --user
```

To update, run `git pull` and the script again. The script links new skills, removes links to skills that were deleted, and leaves other skills in those directories alone. It stops without changing anything if a skill of the same name is already installed from elsewhere.

Without `--user`, the script links the skills only into this repository's own `.claude/skills` and `.agents/skills`. An agent started in this repository then finds them without a user-wide installation, which is a way to try them out.

Without `--user`, the script also sets a hook in this repository's own Git configuration that runs [check-skill-steps.py](scripts/check-skill-steps.py) before each push. The hook blocks a push that changes files under `skills/` when Claude Code's session logs don't show that the skills required for a skill change were loaded: writing-skills, writing-text, and tidy-docs. For such a push, it also warns, without blocking, about Markdown files that seem not to have been opened since the work began, because tidy-docs covers the whole repository.

## Getting started

You don't need to name a skill. The agent loads one on its own when a request matches it, such as "find out why the chart stutters and fix it" for [fix-bug](skills/engineering/delivery/fix-bug/SKILL.md). When you're not sure what to do next, ask, and [guide](skills/engineering/workflow/guide/SKILL.md) suggests the next skill.

Nine skills load only when you call them by name, such as `/spawn` in Claude Code: collect, pending, progress, quick, restate, spawn, teach, warmup, and yield.

## How I use them

I talk to the agent in one main session, mostly by voice dictation. My [global agent instructions](https://github.com/mrzli/archon/blob/master/data/home/.agents/AGENTS.md), kept in my workstation setup [Archon](https://github.com/mrzli/archon), give every question, option, and work item an ID, such as F2 or B7d2, so I can answer or approve each one briefly.

- **Discussion and implementation run side by side.** Every implementation request, one change or many, goes through [queue-work](skills/engineering/workflow/queue-work/SKILL.md), which hands it to background agents, and the discussion moves on to the next items. I get the work done in the foreground only when I name [implement](skills/engineering/delivery/implement/SKILL.md), ask for it here and now, or am in quick mode (below). Three skills start in the main session with me, then queue the rest through queue-work:
  - [fix-bug](skills/engineering/delivery/fix-bug/SKILL.md) diagnoses a bug whose cause is unknown or only guessed, then queues the repair.
  - [refactor](skills/engineering/delivery/refactor/SKILL.md) plans the restructuring, then queues it.
  - [optimize](skills/engineering/delivery/optimize/SKILL.md) sets the performance target and its measurement, then queues the measured attempts.
- **To try changes out quickly,** I call [quick](skills/engineering/delivery/quick/SKILL.md). Until I end the mode, the main session makes each change itself, with no reviews and, once the change works, only quick checks. Whatever I keep gets the skipped work before it goes into the main branch. A background agent can do that work for the changes made so far while the mode stays on.
- **A point that needs a longer discussion gets its own session,** so it doesn't crowd the main session. See [Forks](#forks).
- **After a break,** [warmup](skills/conversation/warmup/SKILL.md) says where the work stopped and suggests a few small steps to get back into it. It reads Claude Code and Codex session files from their default locations.
- **Work that belongs in another repository goes there as a handoff.** When a discussion in one repository settles a change that belongs in another, [handoff](skills/conversation/handoff/SKILL.md) writes a document describing the change and gives me its path. I paste the path to an agent working in that repository. For example, a new rule for my global instructions agreed while working on another project goes to Archon this way.
- **An effort across repositories runs from one session.** When each repository has its own session open, [coordinate](skills/conversation/coordinate/SKILL.md) makes the session that starts the effort its hub, usually the one where the need came up. It sends each repository's session its work by message and collects their reports, so I follow the effort in one window. What I approve in one window counts in the others, except that a session asks me in its own window, once per effort, before it merges into the main branch or pushes, and each time before it destroys something.

### Forks

A fork is a new agent session in its own terminal tab, opened to discuss one point from the main session. Three skills work together:

1. [spawn](skills/conversation/spawn/SKILL.md) opens the fork. `/spawn F2` starts it from a short brief about item F2. The brief numbers its items afresh, so F2 becomes topic A in the fork.
2. I discuss F2 in the fork. The changes and handoffs I agree to there wait for the main session.
3. [yield](skills/conversation/yield/SKILL.md) records the result. `/yield` in the fork writes a short note of what was decided, which changes I agreed to, which handoffs to other repositories it needs, and what is still open. Running it again replaces the note with the latest state.
4. [collect](skills/conversation/collect/SKILL.md) brings the result back. `/collect` in the main session reads the note, queues the changes agreed for now with queue-work, adds the rest to the backlog, and writes the handoffs, so every change to the repository and every handoff is made from the main session.

A fork can open forks of its own. spawn records which session opened each fork, so the sessions form a tree. `/collect` takes in the notes of every session below the one it runs in, at any depth, so the main session can also collect a note from a fork of a fork.

spawn needs Claude Code running in herdr or tmux. yield works only in a fork that spawn opened. collect works in such a fork and in the main session above it.

## How the skills improve

Most changes come from my own work with the agents. Two of the skills review that work:

- [improve-workflow](skills/engineering/workflow/improve-workflow/SKILL.md) goes through my past sessions, such as the places where I corrected the agent or repeated a step by hand, and proposes the change that would have prevented the problem, in a skill, the project's instructions or tooling, or my global instructions.
- [maintain-skills](skills/engineering/workflow/maintain-skills/SKILL.md) reviews the collection as a whole. It counts how often I use each skill in my session history, checks that each name and description matches what I actually ask for, and keeps the skills consistent with those global instructions. It runs routing tests, realistic requests that check a fresh agent loads the right skill. When I ask for an in-depth review, it reads all the skill text against my global instructions, line by line, and searches for new sources of ideas.

maintain-skills also looks through [Matt Pocock's skills](https://github.com/mattpocock/skills), [pstack](https://github.com/cursor/plugins/tree/main/pstack), and [Superpowers](https://github.com/obra/superpowers) for new ideas. It adopts one only when it fits how I work and solves a problem I actually have, or as a small trial. It changes its list of sources only after I confirm each change.

The reviews and their results are kept in [.scratch/skills](.scratch/skills).

## Skills

### [Docs](skills/docs)

| Skill | Description |
| --- | --- |
| [glossary](skills/docs/glossary/SKILL.md) | Keep a project's agreed terms and short definitions current. |
| [tidy-docs](skills/docs/tidy-docs/SKILL.md) | Review and clean up documentation in a repository. |
| [writing-agents](skills/docs/writing-agents/SKILL.md) | Guide the writing of `AGENTS.md` files. |
| [writing-skills](skills/docs/writing-skills/SKILL.md) | Guide the writing of agent skills. |
| [writing-text](skills/docs/writing-text/SKILL.md) | Make text concise, clear, and direct. |

### [Conversation](skills/conversation)

| Skill | Description |
| --- | --- |
| [clarify](skills/conversation/clarify/SKILL.md) | Explain a topic, how something works, or part of the conversation more clearly, or check the user's understanding, splitting longer explanations into manageable parts and answering one point at a time once the user is lost. Defaults to the last response. |
| [collect](skills/conversation/collect/SKILL.md) | Take in the notes of the sessions below this one, at any depth, apply their decisions, queue the changes agreed for now, add the rest to the backlog, and write the handoffs they call for. |
| [coordinate](skills/conversation/coordinate/SKILL.md) | Run one effort across repositories from the session that started it, the hub, which messages a live session in each other repository, instead of passing handoffs between them. |
| [handoff](skills/conversation/handoff/SKILL.md) | Write a document so another agent can continue the work, in a new session or in another repository. |
| [interrogate](skills/conversation/interrogate/SKILL.md) | Stress-test a plan or idea through structured rounds of questions. |
| [pending](skills/conversation/pending/SKILL.md) | List only what waits on the user: answers needed, actions to take, and one line on what is running. |
| [progress](skills/conversation/progress/SKILL.md) | Report only the progress of queued work: what is done, running, and remaining, with each item's time or estimate and totals of work time and wait time. |
| [recap](skills/conversation/recap/SKILL.md) | Summarize where the work or discussion stands, including decisions, open questions, and status, or report only what waits on the user or only the progress of queued work. |
| [restate](skills/conversation/restate/SKILL.md) | Restate the user's goals and problem in clear words, including long or dictated requests. |
| [spawn](skills/conversation/spawn/SKILL.md) | Open a fork in a new terminal tab to discuss one point, from a short brief. |
| [warmup](skills/conversation/warmup/SKILL.md) | Get back into a project after a break, with a very short summary and a few small steps. |
| [yield](skills/conversation/yield/SKILL.md) | Write a short note of what a fork has resolved, for the sessions above it to collect. |

### [Learning](skills/learning)

| Skill | Description |
| --- | --- |
| [teach](skills/learning/teach/SKILL.md) | Teach a topic through lessons that track the user's progress across sessions. |

### [Engineering](skills/engineering)

#### [Planning](skills/engineering/planning)

| Skill | Description |
| --- | --- |
| [design](skills/engineering/planning/design/SKILL.md) | Choose a technical approach and record the important tradeoffs. |

#### [Delivery](skills/engineering/delivery)

| Skill | Description |
| --- | --- |
| [implement](skills/engineering/delivery/implement/SKILL.md) | Build a scoped code change, verify it, and resolve review findings. Other skills and agents delegated the work run it, or I do, when I name it or ask for the work here and now. |
| [review-code](skills/engineering/delivery/review-code/SKILL.md) | Review a change against intended behavior, project conventions, and safety, with actionable findings graded by severity. |
| [fix-bug](skills/engineering/delivery/fix-bug/SKILL.md) | Diagnose a failure, repair its cause, and verify the fix. |
| [optimize](skills/engineering/delivery/optimize/SKILL.md) | Improve a measured performance metric through keep-or-revert attempts. |
| [refactor](skills/engineering/delivery/refactor/SKILL.md) | Improve code structure while preserving required behavior. |
| [quick](skills/engineering/delivery/quick/SKILL.md) | Try changes out quickly on a branch without the usual process, then keep or discard them. I call it by name. |

#### [Investigation](skills/engineering/investigation)

| Skill | Description |
| --- | --- |
| [investigate](skills/engineering/investigation/investigate/SKILL.md) | Resolve a concrete unknown through inspection, research, or experiments. |
| [review-architecture](skills/engineering/investigation/review-architecture/SKILL.md) | Check code structure against the project's and my architecture rules, check its central names, summarize its modules, and prioritize evidence-backed improvements. Can also look across my other projects for code worth moving into a shared library. |
| [review-project](skills/engineering/investigation/review-project/SKILL.md) | Look briefly over a whole project for what I forgot and what to improve, and name the skill that would follow up each point, if one fits. |

#### [Workflow](skills/engineering/workflow)

| Skill | Description |
| --- | --- |
| [queue-work](skills/engineering/workflow/queue-work/SKILL.md) | Implement requested work in background agents, one change or many, in dependency order, while I keep discussing the next items. |
| [create-project](skills/engineering/workflow/create-project/SKILL.md) | Create a new project from my project template, with its layers, its starting files filled in, and optionally its GitHub repository. |
| [guide](skills/engineering/workflow/guide/SKILL.md) | Choose the next activity or skill from the user's situation, with a concrete example invocation. |
| [improve-workflow](skills/engineering/workflow/improve-workflow/SKILL.md) | Improve the development process using evidence from completed work. |
| [maintain-skills](skills/engineering/workflow/maintain-skills/SKILL.md) | Review the skill collection and external sources for useful additions, improvements, consolidation, or retirement, or review it in depth, reading all its text and searching for new sources. |

## Credits and license

Some skills are based on [Matt Pocock's skills](https://github.com/mattpocock/skills) and [pstack](https://github.com/cursor/plugins/tree/main/pstack). [LICENSES.md](LICENSES.md) lists them with their licenses.

The skills are under the [MIT License](LICENSE).
