---
name: design
description: Choose a technical approach for a scoped change by comparing meaningful alternatives and their tradeoffs. Use when interfaces, data, architecture, or migration choices need resolution before implementation.
---

Produce a technical decision that fits the requirements and existing system. Keep the depth of design proportional to the consequences and reversibility of the choice.

## Understand the constraints

Read the request or specification, project instructions, relevant code, tests, and existing architectural decisions. Identify required behavior, compatibility obligations, operating constraints, and the decision that remains open. Design the target directly, without transitional layers, except where the user's rules for code design call for a compatible form. Without such rules, keep one only for consumers outside the repository, or when the project or the user asks for one. Persisted data is no exception. Preserve settled product choices. Expose contradictions rather than silently redesigning the feature.

Inspect the current approach before introducing a new abstraction or dependency. Trace who calls the affected interfaces and what they rely on, including errors, ordering, data ownership, and side effects. Resolve factual uncertainty through inspection or focused investigation.

## Compare approaches

Consider the simplest viable change and materially different alternatives where there is a real tradeoff. An obvious, reversible choice may need only a short rationale. For consequential choices, compare options against the actual constraints, including implementation cost, compatibility, operational burden, maintainability, and verification. Rank them as the user's rules for recommendations and designs say. Without such rules, weigh the quality of the result far above implementation effort.

Favor interfaces that hide complexity from callers and keep related behavior understandable in one place. Add abstractions for demonstrated variation or complexity, rather than hypothetical future flexibility. Use the project's terminology, and record each new or renamed concept using the `glossary` skill. A particular design vocabulary or pattern is not a requirement.

For a new interface, write two or three realistic call sites before the types and fit the types to them. Reject shapes that offer two ways to do one task, require keeping parallel lists in sync by hand, expose internals to callers, or give one piece of state more than one writer.

Describe the important interfaces, state transitions, data changes, and failure behavior. Include rollout and recovery where the design affects existing users or stored data, and migration where a compatible form is kept. Otherwise, say which stored data would be lost. Use a small diagram, contract, or code sketch when it makes the decision clearer than prose.

Identify how the design can be tested through observable behavior. If a choice depends on uncertain feasibility, performance, or undocumented library behavior, gather evidence with a focused experiment before presenting it as settled. Rely on behavior a library or tool does not document only as the user's rules for code design say. Without such rules, ask the user first. Separate evidence, assumptions, and expected benefits.

When choosing an approach requires trying an interaction or comparing concrete UI or logic alternatives, build a small disposable demonstration in the project's scratch area or a temporary directory, and use it and the user's feedback as evidence for the design.

When the design grows to fix neighboring problems, propose a first slice as the user's rules for recommendations and designs say. Without such rules, tell the user, propose a first slice that later slices extend, and record each complicated neighboring change as a backlog item, or as a `.scratch/` record when the project has no backlog.

## Record the decision

Recommend an approach with its reasons, rejected alternatives, and remaining risks. Make routine technical choices within the authorized scope. Ask for user judgment as the user's rules for approval say. Without such rules, ask when alternatives materially change product behavior, cost, compatibility, or an established commitment that the evidence cannot settle.

Keep a design still under discussion in `.scratch/design/<descriptive-slug>.md`, or the project's convention. When a design is accepted, move its decisions to the existing specification or the project's design records, or, for a substantial standalone decision with no established location, to `docs/design/<descriptive-slug>.md`. When a design is worked out in conversation across several exchanges or sessions, write each decision to its working record when it is agreed, not at the end, and note rejected options and open questions there too. Label unresolved proposals as such. Leave task breakdown out of either record.

Finish when the next implementer can understand the chosen approach, constraints, verification strategy, and remaining blockers. Design alone does not request production implementation.
