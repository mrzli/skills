---
name: create-project
description: Create a new project repository from the user's project template, with its layers, its starting files filled in for the project, and optionally its GitHub repository. Use when the user asks to create, start, set up, or scaffold a new project or repository. Not for adding the template to an existing project.
---

Create a project that is ready to work in. The user should not have to point out missing setup afterward. The work is done when:

- the project exists with the layers it needs, and its `bin/dev verify` passes;
- its starting files describe this project, with no placeholder or template text left;
- the two commits exist, as "Commit" describes, and the GitHub repository and the push exist when the user asked for them;
- the user has a short report of what was made and what is still open.

`create` is the project template's command that makes the project. It runs from the template's repository, `project-template`, as `bin/dev create`. Read the template's README for its current interface and layers before you start, and follow it where it differs from this skill.

This skill does not join an existing project to the template. Point the user to the template's `add` command for that.

## Gather what the project needs

Collect, in one round of questions:

- the project's purpose, in a few sentences, and the one-sentence description for GitHub;
- its languages, and any framework or kind of program, such as a CLI, a library, or a desktop app;
- its path, `<projects root>/<owner>/<name>`, where `create` takes the GitHub owner and the name from the last two folders. Suggest one from where the user's other projects live;
- whether to create the GitHub repository, private or public, and whether to push. Creating a repository on GitHub and pushing to it are outward-facing, so the user's answer here is what allows them. Ask again before either step if the plan changes afterward.

Use what the conversation and any handoff or design record already settle, such as a handoff that names the language and the first slice, and ask only for the rest. Read such records in full, since they hold the material for the starting files.

## Pick the layers

A layer is a folder of the template under `layers/` that gives a project part of its files, such as general rules, the tooling, or one language. Pick from the layers the template's README lists. `create` adds no layer on its own, so list every one the project needs:

- the general and tooling layers;
- one layer for each of the project's languages, and the layers for its frameworks.

Pass them to `create` as `--layers`, a comma-separated list of their paths under `layers/`, such as `base,tooling,languages/rust`. The project's marker file, which records the template layers the project uses, lists exactly these layers.

Each layer's `sync.json` lists the layers it requires. When the list lacks one, `create` refuses it and names the missing layer. Add that layer when it fits the project. Otherwise ask the user.

When the project needs something no layer gives, such as a language the template lacks, tell the user before creating. A gap that other projects would share belongs in the template, as a change for `project-template`. A need only this project has goes into its own files after `create`.

## Create

Run `create` with the path, the layers, and the description. Add the GitHub visibility only when the user asked for the repository.

`create` makes the first commit, the plain template that passed `bin/dev verify`.

When `create` fails, report its output to the user. Its output says where it failed, and that decides the next step:

- A failure in its checks, before `create` writes anything, changes nothing. Such failures include an existing path, a missing owner folder, an invalid name, a layer that does not exist, uncommitted changes in the template, or, with the GitHub repository, a missing `gh` login or an existing repository of that name. Fix the cause and run `create` again. When the fix is the user's call, such as a taken name or an existing GitHub repository, ask the user. When it refuses the list because a required layer is missing, handle it as "Pick the layers" describes and run it again.
- While it makes the local project, `create` removes the unfinished folder. Fix the cause and run the same command again.
- While it creates the GitHub repository, the local project stays. Go on with filling and committing. Once the cause is fixed, and before any push, create the repository with the template's `bin/dev repo create <path> --visibility <private|public> --description <text>`.

## Fill the starting files

The starting files are the ones the layers copy once for the project to own: AGENTS.md, the README, the architecture document, and the backlog. Find them through the template's README and the layers, not by guessing their paths. Fill each one from what was gathered:

- AGENTS.md: the project's own rules beside the shared conventions the layers give, as the `writing-agents` skill describes. Keep the shared rules where the template puts them.
- The README: what the project is for, what it needs, and how to run it.
- The architecture: the units the project starts with, which may use which, and what it touches outside the repository, such as stored data, other projects, and secrets. Record only what is decided.
- The backlog: the first items, starting with the first slice of work, then the follow-up work the conversation or handoff names. Put every undecided question here as an open item instead of deciding it in the other files.

Remove every placeholder and every template instruction meant for this step. Write the text as the `writing-text` skill describes.

Then check the setup as a whole for what this project needs and the layers did not give, such as a `.env.template` for its secrets, ignore rules for files it generates, or a data folder outside the repository that it writes to. Add what is specific to the project, and report the rest as gaps in the template.

## Commit

Run `bin/dev verify` in the new project, and commit the filled files as the second commit. Follow the user's rules for branches and review, since AGENTS.md holds rules that agents follow. Without such rules, commit on `master`.

When the user asked for it, push `master` and set its upstream, once the second commit is on it.

## Report

Tell the user:

- the path, the layers, and the GitHub repository with its visibility, or that none was made;
- the starting files and what each now says, in a line each;
- the open items in the backlog;
- any gap found in the template, with a handoff for `project-template` when the user agrees to the change.
