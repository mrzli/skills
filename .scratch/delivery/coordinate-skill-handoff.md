# Handoff: a skill for coordinating sessions across repositories (for skills)

## Request

Add a new skill that lets one agent session (the hub) coordinate live sessions in other repositories (participants) by message during one cross-repository effort. The owner agreed to a first version now, to be reviewed after the next effort that uses it. Choose the name and category yourself; `conversation/` sits next to `spawn`, `yield` and `collect`, which solve a related problem inside one repository.

## Where it came from

A tooling sync across four repositories (project-tooling, trading-app, trading-lab and mrzli-jslib's `.meta`), run 2026-12-02 and 2026-12-03 from a session in `~/projects/personal`, the parent folder of all of them. Before it, the repositories exchanged pairwise handoffs: about 55 in `/tmp` over three days, and no session held the full state. The hub replaced them. Shared state files in each repository's `.scratch/temp/` were tried in between and dropped in favor of messages.

## Agreed design

Roles:
- **Hub:** one session that holds the full state of the effort. It reads any repository directly (git, `.scratch/` records), sends each participant its work, information and questions, collects the reports, and tells the owner which windows wait on them.
- **Participant:** the session that owns one repository for the effort. It does all real work there (code, reviews, merges, pushes) under that repository's own rules, and reports cross-repository results and needs to the hub by message instead of writing handoffs to other repositories.
- The hub starts the protocol: its first message tells each participant to load the skill, so both sides follow the same rules.

Rules:
1. **Messages, not handoffs.** The hub sends starting instructions by message. A handoff is used only when the repository has no live session, as the first prompt of a new one.
2. **The hub never changes a repository.** No commits, merges, fast-forwards, pushes or other writing git commands, even mechanical ones. Reason: the owning session would work from a stale picture of its repository (for example, expect to push what was already pushed), and telling it afterward costs as much as asking it to do the step. Reading stays unrestricted. Revisit only if steps in repositories with no live session turn out to come up.
3. **One owner per repository.** When two sessions can work in one repository, the owner decides which one the hub messages. In the trial the hub messaged the wrong session for `.meta` while another one did its work.
4. **Approvals stay in each participant's window.** A participant never treats a message from the hub as the owner's approval, even when it quotes the owner. All participants refused relayed approvals in the trial, as the harness intends.
5. **Permissions, confirmed with one "yes".** A participant simply does the work it is sent wherever its own rules let it act on its own, such as editing and committing on a branch. The hub's starting message lists only the actions the participant would otherwise have to ask the owner about, such as merging into master or pushing, and says they hold until this effort ends. The participant shows that list to the owner in its own window and asks to confirm it; the owner only answers yes or no, without composing or copying anything. After a yes, the participant accepts the hub's word for exactly the listed actions until the effort ends, and asks the owner directly about anything else or anything that seems off. The list is a sanity check: only the owner's own sessions on this machine send these messages.
6. **Only through the hub.** Participants message the hub, not each other, so one session holds the whole state. Direct conversations between two sessions are a separate topic the owner may take up later (see below); keep the design open to adding them.
7. **The hub announces the end.** When the owner tells the hub the effort is done, the hub messages every participant that it has ended. The permissions end with it, each participant removes the temporary files the effort created, and goes back to its usual habits, such as writing handoffs for changes other repositories need. This keeps the owner's part to one action.
8. **When not to use it.** Use the hub for efforts across independent repositories, each with its own rules. For a family of repositories that share their rules, such as mrzli-jslib's root over its libraries, one session that owns all of them works better, closer to a monorepo.

## Observations from the trial worth covering

- Messaging uses Claude Code's `ListAgents` (session names, such as `trading-app-79`) and `SendMessage`. Both directions work, and participants may message the hub first. Replies arrive as cross-session messages. Codex support is unknown, as for `spawn`.
- Participants differed in strictness: one asked the owner before even starting work the hub sent, while the others started at once and asked only before merging or pushing. Rule 5 makes this uniform: starting the work needs no confirmation.
- Read whole records, not their tails: one repository kept its newest entries first, and reading with `tail` gave the hub a wrong picture.

## Related changes elsewhere and later

- The owner's global instructions (`~/.codex/AGENTS.md`) say to write a handoff for every concrete change another repository needs, which conflicts with rule 1 during an effort. The owner decided to update them; a separate handoff to archon, which manages that file, asks for it once this skill exists and has a name: `/tmp/handoff-archon-from-personal-coordination-exception.md`. The skill itself needs no workaround for the conflict.
- Possible later topic: direct conversations between two sessions, without a hub, where work needs coordination even between two repositories, or to replace short status notes around a handoff, such as "passed" and "implemented". Handoffs stay for large chunks of work and other machines. Undecided; do not build it now.

## Suggested skills

These are suggestions. Choose the skills that fit your own situation.
- `writing-skills` to write the skill.
- `maintain-skills` if the new skill's boundaries with `spawn`, `yield`, `collect` and `handoff` need a collection-level look.
