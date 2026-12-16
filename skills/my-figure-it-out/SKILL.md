---
name: my-figure-it-out
description: Runs a medium-sized task that has no written implementation plan, such as a migration across many call sites or a multi-part change, by framing a checkable definition of done, capturing a baseline, and working in small verified units, then reporting results with evidence. Use when the user invokes /my-figure-it-out or $my-figure-it-out.
metadata:
  short-description: "A task too big to just do and too small for a written plan, such as a migration across many call sites. Works in small verified units and reports with evidence."
  example: "/my-figure-it-out move every caller to AsyncStore"
disable-model-invocation: true
---

# Figure it out

For a task too big to just do and too small to need a written plan: frame it, build the check first, work in small verified units, and hand back results the user can trust without redoing the work.

The task is what the user typed after the skill name, or else what the conversation is about.

## 1. Frame

Before changing anything, read enough of the code to state:

- **Done, as a checkable statement.** Not "migrate the callers" but "every caller uses `AsyncStore`, `SyncStore` is deleted, the test suite passes, and the output snapshots match the baseline".
- **The size of the work.** Rough counts: files, call sites, units. Name any blockers the reading turned up.
- **The rigor it deserves.** Changes that are hard to reverse, or that many things depend on, get more checks. Low-stakes, reversible steps get fewer. Rigor means checks and evidence, not effort.

If the run will take hours rather than minutes, show the user this framing once and wait for a go-ahead. Otherwise, state it and start.

## 2. Build the check first

Capture the current behavior before any change: test results, output snapshots, counts, timings, whatever the definition of done compares against. The final check should read "before versus after", not "looks right".

If there's no practical way to check the result, say so now, not at the end.

## 3. Work in small units

Split the work into units that each end in a checkable state, riskiest unknown first. For each unit:

1. Make the smallest change that advances it.
2. Run the check against the real result. Follow [Prove it works](../my-engineering-principles/references/prove-it-works.md) when choosing the expected result and checking side effects.
3. Keep the change if it moved toward done, and revert it if it didn't.

Follow [Small verifiable steps](../my-engineering-principles/references/small-verifiable-steps.md). Check each unit before starting the next. Keep the failing run as evidence and commit the test with the fix once it passes.

- When the same edit repeats across many places, follow [Script the work](../my-engineering-principles/references/script-the-work.md).
- When a check passes too easily, suspect the check before trusting the result.
- If you delegate units to subagents, follow [Delegate to subagents](../my-engineering-principles/references/delegate-to-subagents.md) and review the actual diffs and outputs.
- If the check itself turns out to be wrong, fix it as its own step instead of working around it.
- Note each decision as you go: what you chose, why, and the evidence.

## 4. Report

- **Done, and the result.** The definition from step 1, and the outcome for each part: **verified**, **not verified**, or **inconclusive**. Inconclusive is not a pass.
- **Evidence.** The before and after comparison, with the commands to rerun it.
- **Decisions.** The choices that shaped the work, each with its reason and evidence. Include anything tried and reverted.
- **Open.** What's left, and anything the user should check.
