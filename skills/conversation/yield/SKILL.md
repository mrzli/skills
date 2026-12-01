---
name: yield
description: Write a short note of what a forked conversation has resolved, for the sessions above it to take in with collect. Use in a fork opened by spawn, once or again whenever its results change.
argument-hint: "[focus]"
disable-model-invocation: true
---

Record what this fork has resolved so far, so the sessions above it can take it in with the `collect` skill without the user copying summaries. Each fork has one note. Yielding again replaces it with the latest state, so write the whole picture each time, not only what changed.

Write the note in Markdown, kept short. Refer to items by the parent's IDs throughout the note, translating the fork's IDs through the map at the start of its brief, so the note reads in the parent's terms. Refer to an item the map does not cover, such as one created in this fork, by this fork's name and its ID, such as `Claude-1/D`. Source IDs keep the fork's own IDs. The note holds:

- The topic.
- The decisions, each with its reason.
- Agreed to implement: each change the user approved in this fork, as the user's rules for approval say, including choices accepted that way. Without such rules, only changes the user explicitly approved. Give each with the exact names, values, and choices an implementer needs without the conversation. Leave out changes that were discussed but not approved.
  - Give each a source ID made of this fork's name and the item's ID, such as `Claude-1/A1a`, and keep it unchanged in later versions of the note. Leave out the tree's ID, which `collect` adds when it records the item. Give an item without an ID in the conversation the next free one.
  - Mark each item `now`, or `backlog` when the user agreed to it only for the backlog or said not to implement it yet. Mark a replacing item `dropped` when the user dropped the item it replaces, as described below.
- Handoffs needed: for each handoff to another repository that the user asked for or the work called for in this fork, the target repository's path and the change it should ask for, with the exact names, values, and choices the main session needs to write it without the conversation. Do not write the handoff itself, as `spawn` says for forks. Give each a source ID and keep it unchanged, as for agreed items.
- What is still open.

Do not copy items from the notes this fork collected from sessions below it. The main session reads those notes directly, and each note is kept until every session above its fork has collected its latest version. A copy would also go stale when its fork changes the item later. Carry only what the user changed here:

- A changed or dropped agreed item, or a changed needed handoff: give it a source ID of this fork, as for an item new here. Name the source ID it replaces and the version of the note that held it, as `collect` printed it, such as `Claude-1/C2 (replaces Claude-1-1/A1a, version 2)`. When that item already replaced others, name their source IDs and versions too.
- A changed durable decision: list it among this fork's decisions, and name the fork, the decision it replaces, and the version of that fork's note.

Use the argument, if given, to focus the decisions and open points. Always keep every agreed item and needed handoff.

Pass the note on standard input to [agent-joins.sh](scripts/agent-joins.sh) `yield`. The script adds the fork's name, parent, session ID, and version. If it reports that this session is not a fork opened by `spawn`, or not the fork opened in this tab, tell the user and stop.

Treat yielding like a command. Do not announce the step before running it. When it succeeds, write one short confirmation line and nothing else about the step, such as "Saved note version 2". When it fails, report the failure.
