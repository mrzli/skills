---
name: fix-bug
description: Diagnose unexpected software behavior, repair its cause, and verify the fix. Use for a reported failure or regression whose cause is unknown or only guessed, when the user wants it fixed, rather than only investigated. A bug whose cause the user or the report states as fact, or a fix already agreed in an ongoing discussion, belongs to queue-work.
---

Carry the reported problem through diagnosis, repair, verification, and review. A request for diagnosis only belongs to `investigate`.

When the work is a queued item that carries a cause, check it before the repair:

- With a reproduction, confirm the cause with it.
- Without one, build one first, as "Establish the failure" says. If none can be built, check the cause as "Diagnose before repairing" says for an unavailable reproduction.
- When the evidence does not contradict the cause, continue at "Repair and verify". If the evidence does not confirm it either, report the cause as unconfirmed.
- When the evidence contradicts it, do not repair that cause. Diagnose again from "Diagnose before repairing", and report the different cause. If the new repair goes beyond what was agreed, stop and report it as a question.

A cause the report states as a guess, such as "probably X" or "I think it's X", is a hypothesis to confirm or refute here, through the diagnosis below, before the repair.

## Establish the failure

Read the report, relevant instructions, code, tests, and available logs. Establish expected versus actual behavior, affected inputs and environment, and recent changes where relevant. Inspect existing working-tree changes before making your own.

Build the smallest useful reproduction or check that detects the reported symptom. Confirm that it fails for the relevant reason, rather than because of unrelated setup problems. Use an existing test, a CLI or API invocation, a browser interaction, or a focused harness as appropriate. Prefer a fast, repeatable signal, but do not demand perfect minimization before useful investigation can proceed.

For intermittent failures, capture the conditions and failure rate over repeated trials. For performance regressions, establish a comparable baseline and workload, and vet measurements with the checks in [measurement.md](references/measurement.md). Use `optimize` instead when the goal is improving performance rather than restoring it. Keep captured evidence relevant and exclude secrets from shared logs and artifacts.

## Diagnose before repairing

Trace the failing path and form explanations with testable predictions. Use targeted inspection, instrumentation, experiments, or history to distinguish plausible causes. Change one relevant variable at a time when testing a hypothesis and update the explanation when evidence disagrees. When evidence refutes a hypothesis, revert the changes it motivated.

If reproduction is unavailable, continue useful static analysis or log inspection, but distinguish a suspected cause from a confirmed one. Identify the specific access, input, or evidence needed to verify it. Do not present a speculative edit as a proven repair or modify a live environment without authorization.

When finding the cause required a deep investigation, propose a cheap, always-present signal that would have shown it at first look, such as a log line, an assertion, or a diagnostic.

## Repair and verify

Hand off the bounded repair, carrying forward the cause, whether it is confirmed or only stated or suspected, the expected behavior, the reproduction when one exists, and the constraints. Ask to turn the reproduction into regression coverage where practical, to preserve useful reproduction artifacts in the project's test or scratch conventions, and to keep unrelated user work intact. In the main session, ask the questions the diagnosis raised before handing it off.

- In the main session, hand it to `queue-work` as one item, unless the user named `implement` or asked for the work here and now. The user's request to fix the bug is agreement to that repair.
  - Put the reproduction in the item itself, because the implementer starts from the branch tip without your uncommitted changes.
  - Then remove the reproduction files from the working tree, and the temporary instrumentation you added unless it has an explicit ongoing purpose, so they do not collide with the implementer's commits at integration.
- When the user named `implement` or asked for the work here and now, or when the repair is already delegated or queued work, such as in a `queue-work` implementer or `queue-work`'s foreground fallback, use `implement` for it, so a queued item does not queue itself again. Also ask it to remove temporary instrumentation you added unless it has an explicit ongoing purpose.

When you queue the repair in the main session, give the user the cause and its evidence, and end this skill there. The item's review and report come through `queue-work`'s integration. The rest of this skill applies to whoever runs the repair through `implement`.

Correct the cause rather than merely suppressing the symptom. Handling a state is the fix when the system may legitimately be in that state. When the state should never occur, find what produced it instead of guarding where it surfaced. Include other affected paths when they share that cause and remain within scope.

Establish that the check detects the original failure and passes after the repair. Rerun the original scenario and relevant neighboring behavior. For intermittent or performance problems, compare equivalent trials and report the limits of the evidence.

Where `implement` runs the repair, report as `implement` does, with the cause and its evidence, and any remaining uncertainty. Completion requires evidence that the reported behavior is corrected. Otherwise state the unresolved verification or blocker.
