# Skill changes

When repository-local and user-installed skills share a name, use the repository-local copy under `.agents/skills/` or `.claude/skills/`. When testing a skill, report the resolved `SKILL.md` path.

For every skill change, including additions, edits, renames, and removals:

1. Write the change with the [writing-skills](skills/docs/writing-skills/SKILL.md) and [writing-text](skills/docs/writing-text/SKILL.md) skills.
2. Run the repository-local [tidy-docs](skills/docs/tidy-docs/SKILL.md) skill with its default scope. Treat its cleanup edits as part of the same change. Do not invoke it recursively for its own edits.
3. Run `bash scripts/sync-skills.sh` from the repository root to synchronize discovery links in `.agents/skills` and `.claude/skills`.
4. Add or update routing cases for the changed skills, following [maintain-skills](skills/engineering/workflow/maintain-skills/SKILL.md). Run them once the user has installed the changes.

# User's rules

The user's global agent instructions live in `/home/mrzli/projects/personal/mrzli/archon/data/home/.agents/AGENTS.md`, deployed to `~/.agents/AGENTS.md`. Keep the skills consistent with them without depending on them, as [writing-skills](skills/docs/writing-skills/SKILL.md) and [maintain-skills](skills/engineering/workflow/maintain-skills/SKILL.md) describe. Hand changes to that file to archon, as the user's rules for other repositories say.

# Script changes

After changing a script that `scripts/tests` covers, such as `scripts/sync-skills.sh` or a skill's transcript-reading script, run `python3 -m unittest discover scripts/tests` from the repository root.
