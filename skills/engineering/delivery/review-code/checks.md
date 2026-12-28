# Things to check

## Repeated code

Does the project, or another part of the change, already have code that does this?

Applies when the change adds code. Search the rest of the project, not only the diff and the code it affects, also in a small review. Search only for what the change adds, so small reviews stay quick. Report repetition when it has a concrete cost or violates an applicable convention.

- An editor got five save bars and four lists over several days, each built separately. Reviews of the single changes did not report it.

## Not only the normal case

What happens when a step fails, runs twice, is interrupted, comes in another order, or starts from an unexpected state?

Applies when the change does something that can fail or depends on state. Relevant failure cases must be handled.

- A form stayed busy forever after an error.
- A command that rebases a branch and fast-forwards `master` to it could have moved `master` wrongly, overwritten a file that Git ignores, or aborted a rebase that it did not start.

## Outdated texts

After a rename or changed behavior, what do the README, docs, help, and comments still say about the old one?

Applies when the change renames, removes, or changes something that texts may describe.

- A README described a game as it was several changes earlier, with old terms and removed features.

## Everywhere it is used

Does every place that shows or uses the changed thing still work?

Applies when the change alters something used elsewhere. Look beyond symbol search, for affected persisted formats, file or protocol contracts, configuration, and readers in other languages.

- A game's monsters got new colors in the fight, but two lists shown after a run still used the old colors.

## Older data

Can the new code read data saved before the change, and should it?

Applies when the change alters the form of saved data, or adds code that reads or converts an old form.

- Where the project's instructions or the user say it keeps compatibility, such as in production, a change that cannot read old data is a finding.
- Otherwise:
  - Code that reads or converts old forms is itself a finding. Recommend removing it, and never ask for such code. This does not cover forms that consumers outside the repository still rely on.
  - When real saved data would be lost and the project has not said that this is fine, note it in one line of the report, outside the graded findings. The user can then drop the data or have it converted once, outside the program.

Example: a game still listed past runs, but after a change to how runs are saved, the old ones lost their weapon. That is a finding if the project keeps compatibility, and otherwise a one-line note.

## Tests that sometimes fail

Does a test depend on timing, chance, or a fast computer?

Applies when the change adds or changes tests, or code that tests wait for.

- A page test failed in about 40% of its runs.
- A test waited one second for a file watcher, which was too short while other tests kept the processors busy.
