# Handoff: the hub is whichever session starts the effort (for skills)

## Request

Update the `coordinate` skill (`skills/conversation/coordinate` or wherever it lives) for one design decision the owner made on 2026-12-03 in the `~/projects/personal` session that designed the skill:

**The hub is a role in one effort, not a special session.** Whichever session starts an effort is its hub and holds its state, usually the repository session where the need came up. A parent-folder session, like the one in `~/projects/personal`, is optional, not required. A conversation between just two sessions is a hub with one participant, so the skill covers it without a separate mode. The direction varies by effort: if trading-app needs a change in project-tooling, trading-app is the hub; if project-tooling then starts an effort across three projects, project-tooling is that effort's hub.

## What this changes in the current skill

- **"The hub never changes a repository" becomes "the hub never changes another session's repository."** A hub that runs inside a repository keeps working on that repository under its own rules; it is that repository's owner for the effort, and no other session is a participant there. The reason stays the same: each repository has exactly one writer, so no session works from a stale picture of it. Reading other repositories stays unrestricted, by path.
- Hub step 1 currently says each repository has one participant, "also a repository the hub runs in, since the hub does not change it". Change it to match: the hub's own repository has no separate participant.
- "Roles" and the opening: present the hub as the session that starts the effort, and mention that the effort may have a single participant. Keep "the session where the user starts the effort".
- Check the rest of the skill, its description and the collection's records for wording that assumes a hub outside all repositories, or at least two participants, and adjust it.

Unchanged: participants talk only through the hub; approvals stay in each participant's window except the confirmed permissions list; a repository without a live session gets a handoff; the hub announces the end.

## Choosing the hub is the user's call

The owner decided that the user chooses which session is the hub, by asking it to coordinate; a session does not decide on its own to hand the effort to a separate hub session, such as one in a parent folder. Say so briefly, and add no guidance on when a separate hub is better.

## Related

archon's branch `coordination-exception` adds the matching exception to the owner's global instructions; a separate handoff asks it to cover the hub role too: `/tmp/handoff-archon-from-personal-coordinate-hub-role.md`.

## Suggested skills

These are suggestions. Choose the skills that fit your own situation.
- `writing-skills` for the edit.
