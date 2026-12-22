---
name: spawn
description: Open a fork, a new session in its own terminal tab, to discuss one point of this conversation, started from a short brief. The fork's result comes back through yield and collect.
argument-hint: "[point, such as an ID like F2]"
disable-model-invocation: true
---

Open a fork of this session in a new terminal tab, so the user can discuss one point there while this session continues. Forks can spawn forks of their own.

Forks only discuss:

- The script tells each fork not to change the checkout and blocks the file-editing tools there.
- A fork writes its temporary files outside the checkout, such as a throwaway script in its session scratch folder, even where the project keeps temporary files inside the checkout, so they cannot mix with changes there.
- Changes the user approves in a fork pass up through `yield`, and the main session, the one that is not a fork, implements them when it runs `collect`. All changes to the checkout then happen in one session.
- Handoffs to other repositories also pass up through `yield`. A fork writes none. When the user asks for one or the work calls for one, the fork notes only which repository it is for and what change it should ask for, and the main session writes the handoff.

The argument names the point, usually an ID from this conversation, such as F2 or B7d2, and sometimes free text. If no point is given, ask the user which one. Record the fork's topic as the ID plus a few words, such as `F2: zoom cap`, because the ID alone means nothing outside this conversation. When a few words would not say what the fork is about, use the ID plus one sentence. The fork's prompt starts with the topic, and its first reply restates it, so the user can see what the fork is about when they come back to it.

## Brief

The fork is a new session that starts from a brief instead of the whole conversation.

Write the brief in Markdown, kept short. It holds what the fork needs to discuss the point well and nothing else:

- The point and what the user wants from the discussion.
- The decisions, constraints, and rejected options that bear on it.
- Pointers to the relevant files, commits, records, or handoffs, rather than their contents.

Number the brief's items afresh, so the fork starts with short IDs:

- Use the scheme the user's rules for IDs give. Without such rules, use letters A, B, and so on, with parts numbered 1, 2, and so on and their parts lettered a, b, and so on.
- The point becomes topic A, its parts become parts of A, such as F2a as A1, and the other items take the next letters.
- Begin the brief with a map from each new ID to the item's ID here, or to a few words naming it when it has none, such as `A: zoom cap (F2)`, and use only the new IDs after it. The fork uses the map to report its results in this conversation's IDs.

Pass it on standard input to [agent-joins.sh](scripts/agent-joins.sh) `spawn TOPIC` without showing it to the user or asking for approval.

The user never sees the brief, so the script tells the fork to introduce its items. The fork's first reply, after it restates the topic, lists the brief's items with their IDs, each with a few words on what it is, before it discusses anything. After that, the first time the fork discusses one of the brief's items, it introduces it as the user's rules for IDs say for new items, or in a few words on what it is without such rules.

## After spawning

The script names the fork after this session, such as `Claude-1` for the first fork of `Claude` and `Claude-1-1` for a fork of that, records it, and opens it in a new herdr or tmux tab. If it reports that the agent or terminal is unsupported, tell the user and stop.

Treat spawning like a command. Do not announce the step before running it. When it succeeds, write one short confirmation line and nothing else about the step, such as "Opened Claude-1: zoom cap". When it fails, report the failure. The user runs `yield` in the fork to pass its results up, and `collect` here or in any session above to take them in.

Codex is not supported yet. The script starts each fork with a session ID it chooses, recognizes sessions by their session ID, and blocks file editing in forks with Claude Code's tool settings. It is not known whether Codex offers these.
