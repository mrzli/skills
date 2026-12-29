---
name: collect
description: Take in the notes yielded by the sessions below this one, at any depth, apply them to the current work, queue the changes agreed in them to implement now, add the rest to the backlog, and write the handoffs they call for. Use in a session whose forks, opened by spawn, have run yield.
disable-model-invocation: true
---

Bring the results of the sessions below this one into the conversation. Each fork wrote its note with the `yield` skill.

Run [agent-joins.sh](scripts/agent-joins.sh) `collect`. It says whether this session is a main session or a fork and gives its tree's ID, the start of the main session's session ID, and the time the tree started. It prints the notes from the sessions below this one, at any depth, that are new or changed since this session last collected, and records them as read. A note stays until every session above its fork has collected its latest version.

A note from a fork of a fork, marked "via" the forks between, uses the IDs of the fork just above it. Translate them through the map at the start of each of those forks' briefs, starting with the fork just above the note's fork and ending with this session's direct fork. That is the reverse of the order the "via" list shows. The briefs are at `<git common dir>/agent-joins/briefs/NAME.md`. An ID missing from a fork's map names an item new in that fork. Read it as that fork's name plus the ID.

Give each collected item an ID in this session's scheme, as the user's rules for IDs say, and keep its source ID beside it as a tracking key, such as `G3 (Claude-2/A1a)`. Without such rules, refer to each item by its source ID alone.

Fork names restart after a prune, so a note's source IDs are unique only within its tree. Wherever this session records a source ID, such as in the queue, the backlog, a commit, or a handoff's file name, put the tree's ID first, such as `1a2b3c4d/Claude-2/A1a`, and match recorded source IDs in that full form. In the conversation, the short form is enough, because all collected notes come from this tree.

Entries recorded before source IDs carried the tree's ID have only the short form, so also look for that form. Treat such an entry as from this tree only when its date or context shows it, such as a commit since this tree started, and ask in one line when you cannot tell. When you update such an entry, record its full form.

Keep the reply very short: one line per collected note, saying only what happened, then one sub-bullet per new ID that starts with the ID, such as:

```
- Claude-2 (FF1: stock exclusions): resolved, design in docs/design/stock-exclusions.md.
  - G3 (Claude-2/A1a): queued, cap zoom at 400%.
  - G4 (Claude-2/A1b): handoff to archon, allow source IDs beside new IDs, at /tmp/….
```

When nothing was collected, reply `No new notes.` Give each new ID a few words on what it is, as the user's rules for IDs say. Do not summarize the decisions beyond those few words. The notes are now in the conversation. Apply their decisions to the current work from here on, and refer to them when they become relevant.

Record durable decisions from the notes as the user's rules for project knowledge say. Without such rules, put them in the project's tickets or documentation, not only in the conversation.

If an agreed item or a needed handoff conflicts with a decision made in this session since the fork was spawned, ask about it in one line instead of queuing or writing it.

## Agreed items

A note's "Agreed to implement" items were approved by the user in the fork, and each has a source ID, such as `Claude-1/A1a`.

In the main session, implement the items marked `now` through `queue-work` without asking for approval again. While quick mode is on, do not queue them: make them here in the foreground as the `quick` skill says, and record each full source ID in its list of shortcuts, in the change's commit, so a later `collect` finds it in history. When the user discards such a change, commit its source ID as dropped in that list after removing the change, before the list itself is removed. Add the items marked `backlog` to the project's backlog with their source IDs, and start none of them. Every yield repeats the fork's whole picture, so check each item's source ID against the latest item with that source ID in the queue and the backlog, matching the whole ID. Finishing a queue deletes its file, and a backlog item may be done or dropped later, so also search Git history for the source ID, such as with `git log --all -G '1a2b3c4d/Claude-2/A1a([^0-9a-z]|$)'`. The ending keeps the ID from matching a longer one, such as `A1a1`, and `--all` covers branches not merged yet. An item found only in history was integrated or dropped, or is still open in the queue or the backlog on another branch. Handle an item that replaces another, or one whose source ID another item replaced, as "Replaced items" says. Handle each other item by the first of these that fits:

- In none of them, nor in history: add it to the queue or the backlog, as its mark says.
- Dropped, in the queue or only in history, and brought back with the same decision by the fork in its source ID: ask about it in one line. Whether the fork brought it back depends on that fork's previous note that this session collected. When you no longer have that note, treat the item as not brought back.
  - An ordinary item: brought back when that note left it out.
  - A replacing item: brought back when that note, which is the replacing fork's, marked its replacement of the same source ID `dropped`.
- In the queue as dropped: skip it when the decision is the same. When it changed, ask in one line which decision applies.
- In the queue or the backlog with the same decision and mark: skip it.
- In the backlog, or in the queue and not yet started, with a changed decision or mark: update it there, and move it between the queue and the backlog when its mark changed.
- In the queue with a changed decision, already started or integrated: add it as a new item.
- In the queue, already started or integrated, with the same decision but now marked `backlog`: ask about it in one line.
- Only in history, still open on another branch: skip it when the decision is the same, because it is handled there. When it changed, ask in one line which decision applies.
- Only in history, with the same decision and mark: skip it.
- Only in history, with the same decision but now marked `backlog`: ask about it in one line, since a dropped item may need adding again. Also ask in one line when history does not show what happened to it, for the same reason.
- Only in history, with a changed decision: add it as a new item.

Also check the other way. When an item in the backlog, or in the queue and neither started nor dropped, has a source ID from this note's fork but is missing from the note, ask about it in one line, since the user may have dropped it. Judge only by the note of the fork named in the source ID, because other forks' notes do not carry its items.

Start each queued item once it is ready.

## Handoffs

A note's "Handoffs needed" items each name a target repository and the change a handoff should ask for, and each has a source ID. In the main session, write each handoff with the `handoff` skill from its item, and give its path. Name the file as the `handoff` skill says, with the full source ID as its topic and `/` replaced by `-`, such as `handoff-archon-from-trading-app-1a2b3c4d-Claude-2-A1b.md`. The source repository's name keeps files from different repositories apart, and the tree's ID keeps files from different trees apart.

Every yield repeats the fork's whole picture, so check the latest file for that source ID first. For a handoff that replaces another, or one whose source ID another handoff replaced, follow "Replaced items" first. The first file has no number and counts as 1, and the latest is the one with the highest number:

- No file: write it.
- A file that asks for the same change: skip it.
- A file that asks for a different change: write a new file with the next free number added, such as `handoff-archon-from-trading-app-1a2b3c4d-Claude-2-A1b-2.md`, because a session in the other repository may already have used the old one. Say in its line that it changed.

## Replaced items

Take each item's decision only from the note of the fork named in its source ID. A copy of the item in another fork's note never overrides it.

A fork that changes an item from a note below it gives the change its own source ID. It also names the source ID it replaces and the version of the note that held it, such as `Claude-1/C2 (replaces Claude-1-1/A1a, version 2)`. Handle a replacing item after the other items collected in the same run, because the item it replaces may arrive in one of them. Then compare its version with the latest version of the replaced fork's note that this session has collected, as the script's output shows or `<git common dir>/agent-joins/read/NAME.tsv` records for this session:

- The same version: apply the replacement.
  - An agreed item: find the replaced item by the replaced source ID, compare the decision and mark with its latest recorded ones, and take the first case under "Agreed items" that fits. Keep every source ID it replaces, each with its version, beside its ID, such as `G3 (Claude-1/D1, replaces Claude-1-1/C2 v3, Claude-1-1-1/A1a v1)`, and record them in the full form, such as `1a2b3c4d/Claude-1/D1, replaces 1a2b3c4d/Claude-1-1/C2 v3, 1a2b3c4d/Claude-1-1-1/A1a v1`, so later notes from each fork find it.
  - An item marked `dropped`:
    - In the backlog: remove the replaced item. Name every source ID it replaces and the version in the commit that removes it, so a later note from the replaced fork finds the drop in history.
    - In the queue, not yet started: set the replaced item's status to dropped instead of removing it, and record beside it every source ID it replaces, each with its version.
    - Already dropped, in the queue or by a commit in history that names this replacement: skip it.
    - Already started, integrated, or found only in history: ask in one line.
  - A handoff: check and number its files by the replaced source ID, as "Handoffs" says.
  - A durable decision: record the newer one.
- An older version: the replaced fork changed its note after the replacing fork took it in. Ask in one line which decision applies.

When a later note from the replaced fork still holds the replaced item or decision, skip it if it matches that fork's note at the replaced version. That version is recorded beside the item, also when the item is dropped in the queue, or in the commit that removed it from the backlog. For a finished queue, read it in the last committed version of the queue file. Compare with that note where you still have it, such as in this conversation. When it changed, or you cannot tell, ask in one line which decision applies. After the user answers either question, record the replaced fork's latest version beside the item. For the check on items missing from a note, judge an item that replaces others by the replacing fork's note.

## In a fork

Implement nothing, write no handoffs, and record nothing in the checkout, as `spawn` says for forks. Do not repeat collected items in this fork's next note. Carry only the agreed items, needed handoffs, and durable decisions the user changes here, as the `yield` skill says.

## Inactive trees

In any session, the script may report a tree as inactive for 14 days. Ask in one line whether to delete it, and on a yes run the script's `prune` command with the name of the tree's main session. Do not prune without the user's answer.
