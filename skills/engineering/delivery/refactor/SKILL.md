---
name: refactor
description: Improve the structure of a selected area of code while preserving its intended observable behavior. Use for a scoped restructuring, simplification, or internal migration whose purpose is maintainability rather than new functionality. A refactoring already agreed in an ongoing discussion belongs to queue-work.
---

Deliver a structural improvement with evidence that required behavior is preserved. Start from a selected problem. If the target or benefit is unclear, inspect the area and recommend a bounded scope before a broad rewrite. When the work is a queued item that carries a plan, start from it rather than planning again.

## Define what must stay the same

Read project instructions, relevant design decisions, the code, callers, and tests. State the structural problem and the concrete improvement sought, such as reducing duplicated policy or concentrating a change in one place.

Identify observable contracts: results, errors, side effects, persisted formats, public interfaces, and relevant ordering or performance expectations. Distinguish required behavior from an accidental implementation detail. Treat an intentional behavior change or bug fix as separate scope, with its own requirements and evidence.

Inspect the working tree and establish a verification baseline. Add characterization coverage when important behavior is untested, using representative cases at stable interfaces. In the main session, do not write it while planning. The execution below, queued or run through `implement`, writes that coverage first and confirms it passes on the base commit. Record uncertainty instead of assuming that existing tests cover every contract.

## Restructure incrementally

Choose a target structure that addresses the demonstrated problem without unnecessary abstraction. Compare it with the realistic alternative structures and choose the better one, as the user's rules for recommendations and designs say. Use `design` when interface or ownership decisions are consequential. A small refactor may need only a short explanation.

Hand off execution, supplying the observable contracts, preservation constraints, and baseline checks. In the main session, ask the questions the plan raised before handing it off, such as the scope, a new shared module, or a project-wide rename.

- In the main session, hand it to `queue-work` as one item, unless the user named `implement` or asked for the work here and now. The user's request to refactor is agreement to that execution.
- When the user named `implement` or asked for the work here and now, or when the execution is already delegated or queued work, such as in a `queue-work` implementer or `queue-work`'s foreground fallback, use `implement` for it, so a queued item does not queue itself again.

When you queue the execution in the main session, report the queued item, and end this skill there. The item's review and report come through `queue-work`'s integration. The rest of this skill applies to whoever runs the execution through `implement`.

Prefer small transformations that keep checks passing. A large migration of consumers inside the repository may span several commits on the same branch, but the old form must be deleted before the work is complete, and an intermediate state is never merged. Search for references the compiler or type checker cannot see, such as strings, configuration, and documentation. When the refactoring renames a project-wide concept, such as a glossary term, update its entry using the `glossary` skill.

Keep unrelated formatting, dependency updates, and feature additions out of the refactor. Update tests that depend on removed internals while retaining equivalent behavioral coverage. Deleting inconvenient assertions is not evidence of preservation.

## Verify the result

Compare the result against the baseline contracts and exercise affected callers, integration paths, and migration behavior as needed. Measure performance when the refactor affects a relevant performance constraint. Passing unit tests alone may not establish compatibility.

Where `implement` runs the execution, complete the review in it, checking both preservation and whether the new structure addresses the original problem. Report as `implement` does, with what became simpler, the evidence that behavior is preserved, and any remaining compatibility or coverage limits. Finish only when the scoped improvement is achieved without known unintended behavior changes.
