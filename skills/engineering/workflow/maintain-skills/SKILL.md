---
name: maintain-skills
description: Review a skill collection for useful additions, improvements, overlap, and retirement, including names, descriptions, invocation settings, usage, routing tests, and comparison with external skill repositories. Use for repertoire reviews, collection-level problems, changing the list of external sources, searching for new sources, or an in-depth review, which reads all skill text against the user's own agent instructions and also searches for new sources. Use improve-workflow to diagnose friction in completed work.
argument-hint: "[subset of skills, 'in-depth' for a full text review and a source search, or 'source search' for only an external comparison that also looks for new sources]"
---

Keep the collection useful for the user's actual activities. Review the requested collection or subset and recommend evidence-backed changes. A review produces recommendations. Apply changes when already authorized.

## Establish the evidence

Read the relevant skill descriptions and bodies, collection conventions, prior reviews, and available examples of use. Identify the user's recurring activities, missing support, confusing choices, and maintenance burden. When called from another workflow, reuse its findings and limit the review to the affected responsibilities.

Distinguish lack of use from lack of opportunity. If relevant work occurred, determine whether a skill was undiscoverable, deliberately avoided, or unhelpful. Do not infer usage from installation or invent usage counts when records are unavailable. Rare but valuable activities can justify retaining a skill. When the maintenance record lists retired skills, check the reviewed work for the situations each one covered. Recommend restoring one when its situation came up and the work went worse without it.

Check each skill's name, description, and invocation settings. The name should match the skill's current responsibility. The description should state when to use the skill in words users actually say. Invocation settings should match for every agent the collection supports, such as `disable-model-invocation` for Claude Code and `allow_implicit_invocation` in `agents/openai.yaml` for Codex. Let the agent load a skill implicitly when it can recognize the situation from the request. Keep a skill user-invoked when starting it is the user's decision.

Compare the skills with the user's own agent instructions when the project says where they live. Check each skill's references to their rules, its fallbacks, and where each rule lives, as `writing-skills` says. A change to the instructions is for the repository that manages them.

When local transcripts are available, run [skill-usage.sh](scripts/skill-usage.sh) on the collection root, excluding the collection's own repository with `--exclude-cwd`. In Claude Code and Codex transcripts, it counts the main sessions that invoked or read each skill and, in separate columns, the background agents that did. Save its output in the maintenance record, because transcripts can expire. Counts show recorded use, not opportunity.

## Explore sources

Use the repositories and collection subsets named by the user. Otherwise use [sources.md](references/sources.md). Record the last reviewed revision or date and inspected scope in the maintenance record, so later reviews can resume without treating a partial review as complete.

For external comparison, inspect current upstream skill instructions and required companions. Narrow candidates by relevance before reading in depth. On repeat reviews, prioritize changes since the recorded revision. Record what was actually inspected and any access gaps. An unavailable source does not prevent reviewing the local collection.

Compare candidates by trigger, outcome, procedure, dependencies, and stopping point. Shared vocabulary or steps alone do not establish redundancy. Consider whether a coordinator can reuse existing skills, and whether a small local improvement would deliver the candidate's benefit. Account for required tools, maintenance cost, and licensing when adapting external material.

### Change the source list

Changes to the source list are separate from changes to the skills based on those sources, and approving one does not approve the other. Never add, remove, or update an entry in `sources.md`, including its included directories, without the user's confirmation. First list exactly what you would add, remove, or update, with the reasoning for each change. Then make only the changes the user confirms.

- **Add:** look for new sources only in a source search, which runs in every in-depth review and when the user asks for new sources. Propose at most three. A source qualifies when its author uses the skills in real work, the skills are maintained, and they cover the user's activities. Stars and curated lists can lead to a source but do not qualify it. Proposing none is a valid result.
- **Remove:** in any review that looks at the sources, propose removing one that is no longer worth following, such as one that is abandoned, has drifted from the user's activities, or gave nothing useful over several reviews.
- **Update:** in any review that looks at the sources, propose changing an entry when its repository or directories moved. Propose other directories in the same repository only when a source search, or a scope the user expanded, shows that they fit the user's activities better.

## In-depth review

When the user asks for anything in depth, such as an in-depth review or an in-depth comparison, do both of these without asking which one they mean:

- The text review below.
- "Explore sources", with a source search. Changes to the source list still need the user's confirmation, as "Change the source list" says.

In the text review, read the whole text instead of starting from evidence of use. It replaces the `skill-usage.sh` count unless the user asks for that too. Read every skill and its companion files, the collection's own instructions and catalog, and the user's own agent instructions. Beyond the comparison with the user's instructions above, check for:

- Contradictions between skills, between a skill and the user's instructions, and within those instructions.
- References to rules or sections that do not exist.
- Rules repeated across skills.
- Stale references, descriptions, and invocation settings, and broken links.
- Steps that cannot be followed as written, missing stopping points, and script usage that does not match the script's arguments.
- Unclear wording, as `writing-text` describes.

When the text is too much for one careful reading, split it by area among fresh agents:

- Give each agent the user's instructions in full, the previous text review, the record's declined items and open trials, and the changes to the user's instructions since that review.
- Verify the agents' high-severity findings before reporting.

Save the numbered findings and the user's decisions in the maintenance record, and note the review's date in the part later reviews start from. Put the decisions to the user as the user's rules for writing say. Without such rules, give a few at a time, starting with the one that blocks the most.

In a routine review, recommend an in-depth review when the user's instructions or many skills changed substantially since the last one.

## Choose changes

Use these decisions as appropriate:

- Keep a skill with a distinct useful role, even if rarely needed.
- Improve useful skills whose triggers, instructions, or outputs cause demonstrated problems.
- Add a skill for a relevant unmet need when it contributes a reusable procedure beyond an ordinary prompt.
- Merge skills when their situations and outcomes substantially coincide and separation causes confusion.
- Retire a skill when its need has disappeared, another skill fully covers it, or its costs outweigh its value. Propose retirement for a skill that saved usage records show unused for several months, unless reviewed work shows a missed opportunity or the user expects its activity to recur. The user decides.
- Trial a plausible addition or change when evidence is insufficient. Name a representative task and the signal for keeping, revising, or reverting it.

Recommend an idea from an external source only when it addresses a problem observed in the user's work, or as a small trial with a signal for keeping it. Report the ideas you rejected and why.

For each recommendation, give the evidence, benefit, overlap or replacement implications, and evaluation method. Prioritize a small useful set. Keeping the collection unchanged is valid. Distinguish observed problems from hypotheses and avoid treating popularity or upstream changes as a reason to install or overwrite local skills.

## Apply and evaluate

For authorized changes, use `writing-skills`. Preserve useful local adaptations. Update affected references, catalog entries, and discovery links using repository conventions. Check callers before merging or retiring skills. Keep retired content recoverable through version control or the existing archive convention. List each retired skill in the maintenance record with the commit that removed it, the situation it covered, and a representative request.

Validate skill structure and links, check routing against representative requests, and exercise changed mechanics where applicable. Separate these checks from evidence of improved outcomes in later use.

To check routing:

- Keep realistic requests that do not name a skill, with the skills that should load, in the collection's routing cases file, or `.scratch/skills/routing-cases.tsv` if none exists. Include near-misses that should route elsewhere. The exception is cases that check that naming a skill loads it, which may name one.
- Each case runs in a fresh session, so write each request so that session can act on it, with any agreed decision stated in the request. Requests about the conversation itself, such as a recap, are the exception, because a fresh session has no conversation to act on. Such a case checks only which skill loads.
- [routing-test.sh](scripts/routing-test.sh) runs each request in a fresh session, in a temporary worktree when the project is a Git repository, and reports which skills actually loaded. A Claude Code session can look at the project and load skills, but has no tool to edit files, start agents, message sessions, or schedule work. Bash commands that are not read-only are denied unless the user's or the project's settings allow them. A Codex session runs in a read-only sandbox. It does not cover commands that the user's Codex rules allow, MCP servers, apps, or web search. Both use the skill copies installed for the agent. Treat a skill as unavailable rather than missed when the installed copy lacks it.
- Add or update the cases for changed and new skills together with the change, and run them once the changes are installed. Each case costs a full agent run, so run the whole routing cases file only when the user asks.

Save substantial reviews in the existing maintenance record or `.scratch/skills/<descriptive-slug>.md`, including source revisions, decisions, evidence gaps, and follow-up criteria. Reuse that record on later reviews. Remove an earlier review once nothing in it is open and the maintenance record no longer points to it, as the user's rules for project knowledge say. Finish with recommendations or applied changes, validation, and the next evaluation point. Do not schedule recurring reviews unless requested.
