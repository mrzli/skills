---
name: create-project
description: Create a new project repository from the user's project template, with its layers, its starting files filled in for the project, and optionally its GitHub repository. Use when the user asks to create, start, set up, or scaffold a new project or repository. Not for an existing project, such as adding the template or a GitHub repository to it.
---

Create a project that is ready to work in. The user should not have to point out missing setup afterward. The work is done when:

- The project exists as the user confirmed it, with the layers it needs, and its `bin/dev verify` passes.
- Its starting files describe this project, the template's `bin/dev unfilled <path>` lists no fill mark, and the steps of the template's README "After create" section that apply are done.
- The two commits exist, as "Commit" describes, and the GitHub repository and the push exist when the user asked for them.
- The user has a short report of what was made and what is still open.

`create` is the project template's command that makes the project. It runs from the template's repository, `project-template`, at `~/projects/personal/mrzli/project-template`, as `bin/dev create`. Read the template's README for the current interface of `create` and `repo create` before you start, and follow it where it differs from this skill. The layers come from `bin/dev layers`, as "Pick the layers" describes.

This skill does not work on an existing project. Point the user to the template's `add` command to add the template to it, or to `repo create` to create its GitHub repository.

## Gather what the project needs

A layer can limit the project's name or description, or need a program installed. `create` fails when a limit is broken or a program is missing. Before you suggest a path, a name, or a description, read these parts of the template's README:

- Its Requirements section.
- Its description of what each layer gives a project, for the layers this project will likely use.
- The rules for `create`'s arguments.

Before the questions, tell the user in one or two lines roughly how many there are, that a summary to confirm follows, and that answering them creates nothing.

Collect, in one round of questions:

- The project's purpose, in a few sentences, and the one-sentence description for GitHub.
- Its languages, and any framework or kind of program, such as a CLI, a library, or a desktop app.
- Its path, where `create` takes the GitHub owner and the name from the last two folders:
  - The project must sit at `~/projects/personal/<owner>/<name>`, because the tooling layer finds the `@mrzli-jslib` libraries two folders up. The Requirements section of the template's README is the authority on where a project may sit.
  - Suggest an owner from the existing folders in `~/projects/personal/`, such as the one the user's other projects use.
  - Unless the name is already settled, run `scripts/suggest-codenames.sh <owner-folder>` and offer the three codenames it prints, so the user can pick one or give their own. A name is free when neither the owner folder nor the GitHub owner uses it. Say that a codename says nothing about the project, so its real title can be chosen later.
  - The script picks from `references/codenames.md`, which you need not read. Those names are examples. When none suits the project, you may suggest another name.
  - Check any other name, such as the user's own or yours, with `scripts/suggest-codenames.sh --check <owner-folder> <name>...`, and do the same when the owner changes.
  - When the script says GitHub was not fully checked, or not checked at all, tell the user.
  - Say that the name is hard to change later, because the folder, the GitHub repository, and the package names use it.
- Whether to create the GitHub repository, private or public, and whether to push.
- Whether the filled starting files may go into `master` once their review leaves no blocking findings, when the user's rules require the user's word for that.

Ask a question that needs the user's own words, such as the project's purpose, in plain text. A question with a few set answers may use your tool's choice dialog, when it has one.

Use what the conversation and any handoff or design record already settle, such as a handoff that names the language and the first slice, and ask only for the rest. Read such records in full, since they hold the material for the starting files.

## Pick the layers

A layer is a folder of the template under `layers/` that gives a project part of its files, such as general rules, the tooling, or one language. Run `bin/dev layers` from `project-template`. It prints each layer's path, its one-line description, the layers it requires, and its starting files. `create` adds no layer on its own, so pick every one the project needs from that output:

- The general and tooling layers.
- One layer for each of the project's languages, and the layers for its frameworks.
- Every layer that a picked layer requires.

Pass them to `create` as `--layers`, a comma-separated list of their paths under `layers/`, such as `base,tooling,languages/rust`. The project's marker file, `.project-template.json` at its root, records the template layers the project uses: exactly these layers.

Layers that start the same file are alternatives, and a project takes only one of them. For example, `apps/browser-plain` and `apps/browser-react` both start the app in `apps/web/`, on top of `apps/browser`, which starts no page itself. Pick the one that fits the project's framework, or its lack of one, and ask the user when that is not settled.

`create` refuses a list that breaks these rules:

- When the list lacks a required layer, `create` names the missing layer. Add that layer when it fits the project. Otherwise ask the user.
- When two layers in the list start the same file, `create` names the two. Choose between them as described above, and remove the other from the list.

When the project needs something no layer gives, such as a language the template lacks, tell the user in the summary that "Confirm the plan" describes. A gap that other projects would share belongs in the template, as a change for `project-template`. A need only this project has goes into its own files after `create`.

## Confirm the plan

Create nothing, locally or on GitHub, until the user has confirmed a summary of what you are about to create. A wrong name or setting is a hassle to correct afterward, so ask for the confirmation even when the conversation or a handoff already settled every answer.

First make sure the plan can work:

- Settle the name with the user. The summary never holds a placeholder or a name the user has not chosen.
- Read again the parts of the template's README that "Gather what the project needs" lists, for the layers you picked.
- Check that the path, the name, and the description fit the README's limits. Ask the user again only about an answer that does not fit.
- Check that the programs the layers need are installed. When one is missing, name it and ask the user how to proceed.

Then list what you are about to create:

- The project's name and folder.
- Its description.
- The layers in plain words, with what each gives the project, and anything the project needs that no layer gives.
- The GitHub repository with its visibility, and whether you will push to it, or that none is made.
- What goes into the starting files, in a line or two for each.
- Whether the filled files may go into `master` once their review leaves no blocking findings.
- What you chose yourself, rather than the user.
- What stays open for later.

Ask the user to confirm the list or to give more information. When they change or add something, update the list, repeat the checks it affects, show it again, and ask again. Only a clear yes to the complete, final summary counts as confirmation, also after the plan changes. An answer to another question, such as which name to use, never counts as that yes, so do not offer to take it as one.

Creating a repository on GitHub and pushing to it are outward-facing, and the confirmed summary is what allows them. When the plan changes after the confirmation, such as when a failed `create` needs another name or layer, show the user the updated list and ask them to confirm it before you go on.

## Create

Run `create` with the path, the layers, and the description. Add the GitHub visibility only when the user asked for the repository.

`create` makes the first commit, the plain template that passed `bin/dev verify`.

When `create` fails, report its output to the user. Its output says where it failed, and that decides the next step:

- A failure in its checks, before `create` writes anything, changes nothing. Such failures include an existing path, a missing owner folder, an invalid name, a layer that does not exist, uncommitted or ignored files under the template's `layers/`, or, with the GitHub repository, a missing `gh` login or an existing repository of that name. Fix the cause and run `create` again, with these exceptions:
  - When the fix is the user's call, such as a taken name, an existing GitHub repository, or uncommitted work in the template, ask the user. Do not commit, stash, or discard that work yourself.
  - When `create` refuses the list because a required layer is missing or two layers start the same file, handle it as "Pick the layers" describes, ask the user to confirm the changed plan, and run it again.
- While it makes the local project, `create` removes the unfinished folder. Fix the cause and run `create` again. When the cause is the name or the description, first ask the user for one that fits, and to confirm the changed plan as "Confirm the plan" describes.
- While it creates the GitHub repository, the local project stays. Go on with filling and committing. Before any push, run the step `create` names, once any cause it reports is fixed. When the repository was not created, that is the template's `bin/dev repo create <path> --visibility <private|public> --description <text>`. When only setting `origin` failed, it prints the command that sets it.

## Fill the starting files

The starting files are the ones the layers copy once for the project to own, such as AGENTS.md, the README, the architecture document, and the backlog. `bin/dev layers` lists them for each picked layer. `create` fills in the project's name, owner, and description itself.

Each part left to write carries a fill mark in its file's format, such as `<!-- fill: the project's purpose -->` in Markdown, which `create` leaves in place. Replace each mark with the text it asks for, from what was gathered, or do what the mark says instead, such as removing it when the project has nothing for it yet.

The project's tooling notes, `tools/docs/conventions/project.md`, carry no mark, so `bin/dev unfilled` does not list them. The template README's "After create" steps cover them.

What each file says:

- AGENTS.md: the project's own rules beside the shared conventions the layers give, as the `writing-agents` skill describes. Keep the shared rules where the template puts them.
- The README: what the project is for, what it needs, and how to run it.
- The architecture: the units the project starts with, which may use which, and what it touches outside the repository, such as stored data, other projects, and secrets. Record only what is decided.
- The backlog: the first items, starting with the first slice of work, then the follow-up work the conversation or handoff names. Put every undecided question here as an open item instead of deciding it in the other files.

Write the text as the `writing-text` skill describes. When every file is filled, run `bin/dev unfilled <path>` from `project-template`. It lists the fill marks left in the layers' starting files and exits with status 1 when any remain. Fill what it lists, and run it again until it lists none.

Some files belong to the template. Do not edit them:

- The marker file, `.project-template.json`, which only `create`, `add`, and `sync` write.
- The files a layer owns whole, listed under `owned` in its `sync.json`.

Some files are merged: the template owns part of each, and its `sync` command keeps that part up to date. Each picked layer's `sync.json` lists its merged files under `merged`. Put the project's own content outside the template's parts, and do not edit those parts:

- In a JSON file, the template owns some fields and entries. It can also add items to a list, such as `./.oxlintrc.react.base.json` to `extends` in `.oxlintrc.json`. Do not remove such an item, because a sync adds it again when it is missing.
- In a text file, the template owns a block between marker comments, such as `# project-template begin` and `# project-template end`.

Then do the steps in the "After create" section of the template's README that apply to this project, such as writing the project's specifics in `tools/docs/conventions/project.md`. Its steps to fill the marks, commit, and push are this skill's own, in this section and in "Commit".

Last, check the setup as a whole for what this project needs and the layers did not give, such as a `.env.template` for its secrets, ignore rules for files it generates, or a data folder outside the repository that it writes to. Add what is specific to the project, and report the rest as gaps in the template.

## Commit

Run `bin/dev verify` in the new project, and commit the filled files as the second commit. Follow the user's rules for branches and review, since AGENTS.md holds rules that agents follow. Without such rules, commit on `master`. When the commit still waits for the user's word to go into `master`, ask for it in the report, and push only after it is there.

When the user asked for it, push `master` and set its upstream, once the second commit is on it.

## Report

Tell the user:

- The path, the layers, and the GitHub repository with its visibility, or that none was made.
- Whether the second commit is on `master` and pushed, or what it still waits for.
- The starting files you filled or changed, and what each now says, in a line each.
- The open items in the backlog.
- Any gap found in the template, with a handoff for `project-template` as the user's rules for other repositories say. Without such rules, offer to write one.
