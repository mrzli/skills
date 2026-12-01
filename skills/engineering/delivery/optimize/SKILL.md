---
name: optimize
description: Improve a measured performance metric, such as latency, frame time, throughput, or memory, through measured keep-or-revert attempts. Use for slowness or resource use the user wants reduced, or a performance target to reach. Not for restoring a regression, which belongs to `fix-bug`. Performance work already agreed in an ongoing discussion belongs to queue-work.
---

Move one metric toward a target with evidence for every kept change. A regression the user wants restored, or a correctness bug that happens to be slow, belongs to `fix-bug`. When the work is a queued item that carries the metric, workload, stop condition, and frozen command, start from them rather than settling them again.

## Define the target

Read project instructions and the code on the slow path. Name the metric, the direction that counts as better, and a workload that reproduces the user's complaint. Use realistic data size, state, and concurrency. If no workload reproduces the complaint, fix the reproduction before optimizing.

Agree on a stop condition that pairs a target with a minimum number of attempts, so an early lucky result does not end the work. Use the user's numbers when given. Otherwise propose them.

## Build the measurement

Create one repeatable command that runs the workload and prints the metric. Show that it separates the slow case from an easier case, then freeze it for the rest of the work. Vet it with [measurement.md](references/measurement.md) before relying on its numbers.

## Hand off the attempts

Settle the metric, workload, and stop condition with the user, freeze the command, then hand off the attempts below:

- In the main session, queue them through `queue-work` as one item, unless the user named `implement` or asked for the work here and now. The user's request to improve performance is agreement to those attempts. Put the frozen command, and any harness it runs that is not committed, in the item itself, because the implementer starts from the branch tip without your uncommitted changes. Then remove the measurement files from the working tree, so they do not collide with the implementer's commits at integration.
- When the user named `implement` or asked for the work here and now, or when the work is already delegated or queued, run the attempts yourself as below, without `implement`, so a queued item does not queue itself again.

When you queue the attempts in the main session, report the queued item, and end this skill there. The item's review and report come through `queue-work`'s integration. The rest of this skill applies to whoever runs the attempts.

## Measure the baseline

Record the baseline and a passing run of the checks that must keep passing. Locate where the time or resource goes with a profiler or counters, in runs you do not report, and map the hot path to source before forming hypotheses.

## Attempt, measure, keep or revert

Make one change per attempt, based on a hypothesis that names a specific mechanism. Ask before an attempt that changes user-visible behavior or adds lasting structure, such as a new package, service, or module, as the user's rules for approval say. Without such rules, ask about each such attempt. Try ideas in this order, starting with those that remove the most work:

1. Avoid work whose result nothing uses.
2. Avoid repeating work, for example by caching.
3. Do less of it.
4. Do it later, or off the critical path.
5. Do it concurrently.
6. Make it cheaper.

Measure each attempt with the frozen command and run the checks. Keep a change only when the metric moves past run-to-run variation and the checks pass. Otherwise revert it completely. Never stack untested changes. Correctness and simplicity outrank the metric, so revert a win that breaks behavior, and keep a simplification that holds the number.

Commit each kept change separately, following the user's and the project's rules for commits. Without such rules, commit only when asked, and keep each kept change separately revertible. Log every attempt, kept or reverted, in `.scratch/perf/<slug>.md` with the hypothesis, before and after values, and verdict.

On a stall, try a different category of idea or reread the hot path before concluding. Stop when the stop condition is met or the remaining ideas cost more than they would save. Do not relax the target to meet it.

## Review and report

Have the kept changes reviewed with `review-code`, giving it the metric and target, the attempt log, and the check results. Address its findings, and measure again with the frozen command when a correction touches the measured path.

Give the metric and target, and the baseline, the value after each kept change, and the final value, as the user's rules for writing say for measurements across steps. Without such rules, give the same values. Also give each kept change in one line, the number of attempts kept and reverted, the log path, and the most promising untried idea. Also give open questions, placed as `implement` says, and choices beyond the request as the user's rules for approval say. Without such rules, list every choice beyond the request.
