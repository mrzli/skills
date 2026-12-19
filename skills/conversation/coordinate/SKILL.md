---
name: coordinate
description: Coordinate live agent sessions in other repositories by message during one effort, either as the hub session that started the effort and holds its state or as a participant that owns one repository. Use when the user asks a session to run work that needs live sessions in other repositories, even just one, or when a message from a hub session says to load this skill. A repository without a live session gets a handoff instead.
argument-hint: "[repositories or sessions in the effort, or 'end']"
---

Run one effort across repositories from one session, the hub, which sends messages to the participants, a live session in each of the other repositories. The effort may have a single participant. Because the hub holds the whole state of the effort, the user follows it in one window instead of passing handoffs between repositories.

Use this skill for efforts across independent repositories, each with its own rules. For a family of repositories that share their rules, such as a root repository over its libraries, one session that owns all of them works better.

## Roles

- Hub: the session where the user starts the effort, usually the repository session where the need came up. The hub is a role in one effort, not a special kind of session, and it differs by effort. It sends each participant its work, information, and questions, collects their reports, and tells the user which windows wait on them.
- Participant: the one session that owns a repository for the effort. It does all real work there, such as code, reviews, merges, and pushes, under that repository's own rules. It reports results and needs that concern other repositories to the hub.

A session follows this skill as the hub when the user asks it to coordinate the effort, and as a participant when a message from a hub says to load it. Choosing the hub is the user's call. A session does not decide on its own to hand the effort to a separate hub session, such as one in a parent folder.

## Rules for both roles

- Exchange messages instead of handoffs. A participant reports a change another repository needs to the hub, not as a handoff, even where another skill calls for one. Only the hub writes handoffs, as "Hub" says.
- All messages go through the hub. Participants never message each other, so the hub knows everything that happens in the effort. This holds even when the effort has a single participant, where the rule can look moot.
- Approvals stay in each participant's window. A participant never treats a message from the hub as the user's approval, even when it quotes the user. The only exception is the actions the user approved under "Permissions".
- Read whole records, such as a backlog or a log in `.scratch/`, not only their beginning or end. Some keep the newest entries first, so `tail` can give a wrong picture.

## Hub

The hub changes no repository except its own, the one it runs in. In any other repository it runs no commits, merges, fast-forwards, pushes, or other writing Git commands, even mechanical ones. A participant would otherwise work from a stale picture of its repository, such as expecting to push what was already pushed, and telling it afterward costs as much as asking it to do the step. A repository without a live session gets a handoff, not a change from the hub. In its own repository, the hub does the effort's work under that repository's rules, as a participant would. It holds both roles: the hub, which holds the effort's information, and the owner of its own repository, where no other session is a participant. Reading is unrestricted. Read any repository directly, such as its Git history and its `.scratch/` records, rather than asking a participant for what the hub can read.

1. Find the live sessions. Each other repository has one participant for the effort. The hub's own repository has no separate participant. When two sessions could work in one repository, ask the user which one to message, and message only that one.
2. Send each participant a starting message that:
   - says the hub coordinates an effort and names the hub's session, so the participant can reply,
   - tells the participant to load the `coordinate` skill, so both sides follow the same rules,
   - states the effort's goal and the participant's work,
   - lists the actions the participant would otherwise ask the user about, such as merging into the main branch or pushing, which the hub may ask it to take until the effort ends. Leave out what the participant may already do on its own, such as editing and committing on a branch.
3. Send work, information, and questions as the effort moves, and keep track of each participant's state. Pass a result or need that one participant reports to the participant it concerns, or, when it concerns the hub's own repository, handle it there.
4. Tell the user which windows wait on them, such as a participant that asks the user about its permissions list or needs a decision.

When a repository has no live session, write a handoff for it with the `handoff` skill, as the first prompt of a new session there. Once the user has started that session, message it like any other participant.

When the user says the effort is done, or passes `end`, tell every participant that it has ended.

## Participant

Do the work the hub sends wherever this repository's rules let you act on your own. Starting the work needs no confirmation. Handle it as you would the same request from the user, with the skills and workflow you would normally use for that kind of work, such as your usual route for an implementation request. A skill the hub suggests is one candidate in that choice, unless the hub's message explicitly requires it. Report results, and needs that concern other repositories, to the hub by message.

### Permissions

When the hub's starting message lists actions you would otherwise ask the user about, show that list to the user in this window and ask them to confirm it. The user may answer anything: approve all of it, refuse it, approve part of it, or change or add conditions. A plain yes confirms the whole list, so the user need not write or copy anything. That is enough, because only the user's own sessions on this machine send these messages, so the confirmation only checks the list. Keep working on what needs no confirmation meanwhile.

Follow what the user answered, and ask again only where the answer leaves something unclear. Until the effort ends, accept the hub's word for exactly the actions the user approved, under the conditions they set. Tell the hub which listed actions the user approved and under what conditions, so it does not plan on the rest. Ask the user directly about anything else, and about anything that seems off. For a listed action the user did not approve, ask as this repository's rules say. Without such rules, ask before each one.

### When the effort ends

When the hub says the effort has ended, the approved permissions end with it. Remove the temporary files the effort created, and go back to the usual habits, such as writing handoffs for changes other repositories need.

## Tools

In Claude Code, `ListAgents` lists the live sessions by name, such as `trading-app-79`, and `SendMessage` sends a message to one of them. Messages work in both directions, and a participant may message the hub first. Replies arrive as messages from the other session.

Codex is not supported yet. It is not known whether Codex can list other live sessions or send them messages.
