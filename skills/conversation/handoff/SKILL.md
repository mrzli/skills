---
name: handoff
description: Write a handoff document so another agent can continue the work, either the current session's work on this or another machine, or agreed work for a session in another repository, even a single setting or rule change. Use for every handoff, including one the user's rules call for without being asked. A handoff can be limited to a given scope or focus.
argument-hint: "[same or other machine] [scope or next focus]"
---

## Argument

The argument can specify the machine, the scope, or both, in any order:

- **Machine:** whether the next session runs on the same machine or another one. Default to the same machine.
- **Scope:** which part of the conversation or work to hand off, or what the next session will focus on. Default to the whole current conversation. For work passed to another repository, default to that work.

Deliver the document by where the next session runs:

- On the same machine, save it in the operating system's temporary directory (`$TMPDIR`, else `/tmp`), outside the project, and report its path.
- On another machine, give the whole document in your reply, so the user can copy it.

Name a saved document `handoff-<target>-from-<source>-<topic>.md`, such as `handoff-archon-from-skills-response-order.md`, so a session in the target repository can find it. The target is the repository that receives the handoff, and the source is the one it comes from, each by its directory name. A handoff within one repository has the same target and source. The topic is a few words.

## Content

Write a handoff document that summarizes the work in scope, so a fresh agent can continue it. Start it with a title line that names the target repository, such as `# Handoff: one ordering rule for responses (for archon)`.

Right after the title line, add a line with the date and time of writing, read from the clock, the commit the handoff describes when it describes a repository's state, and a reminder to check what is already done, such as "Written 2026-12-29 10:05, at commit c33c025. Check what's already done before you start."

Include a "suggested skills" section naming the skills that may fit the next agent's work. Open it with a line telling the next agent that these are suggestions and that it chooses its skills by its own situation, such as "These are suggestions. Choose the skills that fit your own situation." You cannot know the next agent's situation, such as whether the user will be in an ongoing discussion there.

Refer to items as the user's rules for IDs say for files that outlive the session. Without such rules, name each item by its record and number, such as "backlog 12", and describe any other item in words, rather than by an ID from this conversation.

Reference existing artifacts (specs, plans, decision records, issues, commits, and diffs) by path or URL instead of duplicating their content. Assume another machine has the same repository. For local resources outside the repository, summarize them or include their full contents if very short.

For work passed to another repository, ask only for the change to that repository's files, not for applying or deploying it, because its instructions decide how and when a change is applied.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

Cover the scope's part of the work and the context it depends on, and leave out unrelated threads.

## In a coordinated effort

As a participant in an effort run with the `coordinate` skill, report a change another repository needs to the hub by message instead of writing a handoff. As the hub, write a handoff only for a repository with no live session.

## In a fork

In a fork opened by the `spawn` skill, pass a handoff to another repository up as that skill says for forks, instead of writing it.
