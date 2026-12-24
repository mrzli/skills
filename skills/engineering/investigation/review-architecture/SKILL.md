---
name: review-architecture
description: Assess an existing codebase's structure against the project's and the user's architecture rules and identify evidence-backed improvement opportunities. Use for a periodic structural review, architectural friction, coupling, unclear responsibilities, code that breaks the project's rules, misleading central names, difficulty changing and testing a subsystem, or code and concepts shared with the user's other projects, from one project or across all of them, that might move into a shared library, rather than review of one diff.
---

Produce a scoped assessment, a summary of the modules in scope, and prioritized recommendations. The summary and the rule check let a reader who has not read the code judge its structure. Architecture review identifies worthwhile work. It does not automatically redesign or refactor the codebase. For questions wider than the code's structure, such as what the project is missing, use `review-project`.

## Select the scope

Use the subsystem, concern, or pain point named by the user. If none is given, inspect project purpose, recent change history, and recurring maintenance problems to choose a useful starting area. State the scope and widen it only when necessary to understand dependencies. When the user asks what the project shares with their other projects, or what to extract into a shared library, or for a review across all their projects, also follow "Review across repositories".

Read project instructions, terminology, relevant architectural decisions, and the code itself. Collect the architecture rules from the project's `AGENTS.md` files, its architecture or conventions documents, and the user's rules for code design, such as rules about mutability, global state, or which modules may depend on a framework. Trace representative flows across interfaces, state ownership, persistence, and external dependencies. Use diagrams only when they clarify relationships better than prose.

## Summarize the modules

Summarize the modules in every review. For a whole-system review, cover each top-level module. For a scoped review, cover the modules in scope and name the neighbors they depend on. For each module, give its purpose, public types or interfaces, the state it uses and which module owns it, what is mutable, any global state, and its external dependencies, such as a framework or a service. Use a dependency graph the project generates when one exists. Keep the summaries separate from the findings, and write them so a reader can follow them without opening the code.

## Check the rules

Check the code in scope against each collected rule. Report each violation with the rule, its source, and the files or call paths that break it. When neither the project nor the user states architecture rules, say so and judge the structure by general principles.

## Check the names

For each central name, such as a main type or a function in a module's interface, ask whether it says what the code does and to what. Report each name that fails, with what a reader would wrongly assume or could not tell from it, and a better name.

## Assess the structure

Look for concrete friction: one policy duplicated across callers, a routine change scattered across unrelated areas, hidden coupling, unclear ownership, or interfaces that force callers to understand internal details. Examine how tests exercise behavior and whether the structure makes realistic verification difficult.

Ground each concern in specific files, call paths, examples, or historical changes. Distinguish architectural causes from isolated implementation defects, missing tests, or a lack of documentation. File size, number of modules, or deviation from a favorite pattern is not sufficient evidence on its own.

Evaluate proposed improvements against the system's actual scale, constraints, and maintenance needs. Prefer concentrating related behavior and simplifying interfaces over adding layers by default. Weigh migration cost as the user's rules for recommendations and designs say. Without such rules, weigh one-off migration work far below the lasting benefit. Include the option of retaining the current structure when the benefit does not justify the migration.

Respect existing decisions and explain why new evidence warrants revisiting one. Investigate uncertain performance or operational claims rather than attributing them to architecture without evidence. Separate observed problems from speculative future concerns.

## Review across repositories

By default, the review runs from the current project, the anchor, and looks outward. It finds the user's other projects and looks for code and concepts the anchor shares with them, such as duplicated helpers, parallel types, or the same integration written twice.

When the user explicitly asks for the whole workspace, such as "review the architecture across all my projects", the review no longer centers on the current project. It covers all of the user's projects in the search roots described below, with the same steps. It finds overlaps between any of the projects, not only those the current project shares, and recommends which shared libraries the projects should have, including new ones. Without such a request, run the anchored review.

In both scopes, search only the roots the user names: the folders or repositories that hold the projects to compare. There is no default root, because the user's related projects need not sit next to the current one. When the user has not named the roots, ask for them if the user can answer. Otherwise, such as in a background agent, stop and report that the review needs them. Skip repositories in those roots that are not the user's own projects, such as clones of third-party code. Name the searched roots among the limitations of the reviewed scope in the report.

For each candidate, give evidence from each repository that holds it: the files, types, or call paths in each, and how they differ. Code that looks alike but serves a different role in each project is not a shared concept. Summarize the modules that hold each candidate, in every repository involved, as "Summarize the modules" describes.

For each worthwhile candidate, recommend:

- Whether extraction is worth it at all, including the option of retaining the current structure.
- What goes into the shared library.
- Where it lives: one of the existing projects, or a new project or library created to hold it.
- How the projects depend on it, such as through a package registry, a Git dependency, or a shared workspace.

Leave the detailed design of a library to the `design` skill as the next step. Recommend each change to another repository as a handoff, as the user's rules for other repositories say. Without such rules, describe the change each other repository needs in the report.

## Recommend next steps

Report rule violations and names that fail the check as findings, ranked with the other candidates. For a violation that the project should accept instead of fixing, recommend changing the rule in the place that defines it, through a handoff when another repository manages it, as the user's rules for other repositories say. For each worthwhile candidate, report the affected area, evidence, concrete consequence, proposed direction, expected benefit, migration cost, compatibility risk, and verification needs. Rank by expected value and strength of evidence. A short list or no recommended changes is a valid result.

Recommend a bounded next action: further investigation (the `investigate` skill), technical design (the `design` skill), or a selected refactor (the `refactor` skill). Keep a broad assessment distinct from committing to a replacement architecture. Preserve relevant behavior constraints for the next skill.

Lead the report with the strongest recommendation and what must be learned before acting, including limitations of the reviewed scope. Then give the ranked findings, then the module summaries. For a substantial review or requested record, use the project convention or `.scratch/architecture/<descriptive-slug>.md`. Label the recommendations in the record as proposals until the user accepts them, and give the saved record's path in the report.
