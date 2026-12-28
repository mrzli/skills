---
name: review-code
description: Review a code change for correctness, alignment with the request, project conventions, and safety, such as secrets or unexplained behavior. Use for a diff, commit, branch, pull request, or uncommitted work, including review during implementation.
---

Produce actionable findings about the requested change. A standalone review reports findings. Edits require a request to fix them or an enclosing implementation task that already authorizes corrections.

Review from outside the author's context:

- When you wrote the change or have the author's conversation in context, run the review in a fresh agent if the tools allow, and give it the request, the change scope, and the verification results, not the conversation. Tell it to use this skill, review directly, and report findings only. You make any corrections that are authorized.
- Size the brief as the user's rules for reviews say. Without such rules, for a small, low-risk change, ask the reviewer to read the diff and the code it affects, without broad test reruns or experiments.
- When no fresh agent is available, review the change yourself and identify the result as self-review.

## Establish the review scope

Use the change scope supplied by the user or calling workflow. Otherwise, infer it from the active task and working tree. For uncommitted work, include staged changes, unstaged changes, and relevant untracked files. For a branch or pull request, identify the intended base and comparison point. Ask only if materially different scopes remain plausible.

State the scope being reviewed. Validate any supplied revision before relying on its diff. Keep committed changes and local edits distinguishable. Inspect the file versions actually under review. If there is no change in scope, report that rather than silently expanding the review. Account for every file and hunk in scope, and flag content the task does not explain, such as stray generated files, binaries, or unrelated edits.

Read applicable project instructions and the originating request, specification, or task. A clear conversation request can supply the requirements. If intended behavior is unavailable, review what can be established from the code and project context, and identify the requirements you could not assess.

## Examine the change

Read the full diff, new files, and enough surrounding code, callers, and tests to understand the effect. Follow affected interfaces beyond changed lines when needed to check compatibility and regressions. Concentrate on problems introduced or exposed by this change. Distinguish pre-existing issues.

After reading the diff, read [checks.md](checks.md) and use the entries that fit the change. They are questions to investigate, not findings by themselves.

Check:

- **Intended behavior:** requirements and acceptance criteria are met, existing behavior remains compatible where required, which includes any interface that consumers outside the repository rely on, changes stay within scope, and no lasting structure, such as a new package, service, or module, was added without approval in the request or from the user.
- **Engineering quality:** correctness, project conventions, the user's rules for code design, maintainability, meaningful verification, and reliance on undocumented library behavior. Examine security, data integrity, performance, and operational concerns where the changed behavior makes them relevant.
- **Secrets, in every review:** API keys, tokens, passwords, private keys, credential files such as `.env`, and personal paths or identifiers that should not be committed. For a branch or commit range, check what each commit adds, because a secret a later commit removes stays in the history.
- **Unexplained behavior, in every review:** behavior the request does not account for, such as new network access, downloading and running code, broader permissions or privileges, obfuscated or encoded code, new or changed dependencies and their sources, and weakened verification, such as disabled or deleted tests, loosened linters, or edited hooks and CI.

Treat complexity and naming as findings when they have a concrete cost or violate an applicable convention. Treat a working design as a finding when an alternative is clearly better and its gain justifies its cost, as the user's rules for recommendations and designs say. Without such rules, report it unless its cost is large compared with the gain. An alternative is better when it is simpler to reason about, harder to break later, or better structured. Name the alternative and what it improves. Support the finding with concrete evidence of the current design's cost, as for other findings, such as a rule that future work must remember or two ways of doing one thing. Separate those judgments from demonstrated defects. Prefer useful evidence over stylistic preferences or a fixed catalog of code smells.

Check that tests exercise the intended behavior and could detect relevant failures. A test that would still pass if the code under test returned nothing does not verify behavior. Read supplied verification results and run focused checks when they can resolve a concern. State which checks you ran, which results were supplied by others, and what remains unverified. Passing tests alone do not establish that the requirements are met.

Investigate suspected problems before reporting them. Trace a realistic failing case, reproduce it where practical, unless the review brief rules out experiments, or explain the code path and evidence. When evidence is incomplete, make the uncertainty explicit rather than presenting a guess as a defect. For a risky change, name the fact its safety depends on and how it was established: asserted, located in code, reasoned through, or demonstrated by running it.

## Report and follow through

Present findings in priority order. For each, give the affected file and location, the triggering situation, the consequence, and the supporting evidence or requirement. Suggest a correction when useful. When a finding came from a `checks.md` entry, name the entry. Avoid duplicating the same underlying problem across findings. Grade each finding on this scale:

- **Blocking:** the change must not be completed as it stands, such as a defect in the requested behavior, an unmet requirement, or a safety problem. A secret is always blocking. Say that it must also be revoked if it was pushed.
- **Major:** a real problem worth fixing with the change, although the change works, such as a risky path without a test.
- **Minor:** a local problem with a small cost.
- **Nit:** polish that costs nothing to leave.

Report a design finding as a recommended change for the user to decide, not as an optional improvement. It does not block completion. When the user accepts it, it becomes a new item of work.

Open the report with whether blocking findings exist. End it with a concise assessment of requirements coverage and verification limitations. If no actionable findings remain, say so without implying that unverified behavior is proven correct.

When corrections are already authorized, address findings within scope and recheck the affected behavior and diff. Design findings, and a note that real saved data would be lost, still go to the user. Otherwise, return findings to the user or calling workflow. A follow-up review verifies the actual corrections and their consequences before marking findings resolved. A correction of minor findings or nits that applies the reviewer's suggestions exactly, and changes nothing else, needs no follow-up review.
