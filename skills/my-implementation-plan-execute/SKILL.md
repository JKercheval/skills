---
name: my-implementation-plan-execute
description: Reviews blockers and agreed deferrals before executing an implementation plan one milestone at a time. Stops for the user's review after each milestone and commits only what they approve. Use when the user invokes /my-implementation-plan-execute or $my-implementation-plan-execute.
metadata:
  short-description: "Building a plan one milestone at a time, with open questions raised first and a stop for review after each milestone."
  example: "/my-implementation-plan-execute plans/2026-11-03-done-column.md"
disable-model-invocation: true
---

# Execute an implementation plan

**The plan.** If the user gave a file path after the skill name, read the plan from it. If they pasted the plan, use that. With neither, ask for it.

Work only from the plan, the code, and the documentation the plan links. Don't rely on anything you remember from earlier in the conversation: the plan is the contract, and what isn't in it has to be surfaced, not assumed.

## Review the plan before writing code

Do all of the following, in order:

1. **Read the plan fully:** every milestone, its dependencies, its definition of done, and how the milestones relate. Don't read only the first milestone. Later ones constrain earlier ones.
2. **Read the codebase:** the current architecture, the patterns already in use, and the specific code each milestone will touch. The plan's statements about existing patterns are claims. Verify them against the actual code.
3. **Read the linked documentation:** anything the plan provides or references.
4. **Identify who can resolve each question and when the answer is needed.** Separate decisions the approver explicitly deferred from questions the plan leaves unanswered. For each deferral, confirm the agreed assumption, owner, deadline and affected milestones. Keep the decision visible. Work can proceed under that assumption until its deadline or the first step the assumption no longer covers, whichever comes first.
   - **Ask the user about undecided requirements.** Raise questions about behavior, user experience, scope and milestone order. For example, should a deletion hide the record or remove it permanently? An explicit deferral with an agreed assumption stays open until the answer is needed.
   - **Decide local technical details.** Follow the codebase's patterns, the language's conventions and the development guidelines below. Flag any large or irreversible technical decision, or one that would constrain later milestones, for the user to confirm. Give a recommendation and its reason.

   Also surface contradictions or gaps in the plan, places where the plan conflicts with what the code actually does, and risks the plan didn't address.

**Stop for the initial review.** List current blockers, technical decisions that need confirmation and agreed deferrals separately. Treat an unanswered user decision as a blocker until the user answers it or explicitly defers it with an assumption, owner and deadline. Wait for the user's review even if the list is empty. Start only when the blockers are resolved and the flagged decisions are confirmed, corrected or explicitly deferred.

## Execute the milestones

One milestone at a time, fully, in dependency order.

For each milestone:

- **Check the milestone's dependencies.** Review its requirements and the code it touches. Check deferred decisions before each affected step. If a decision is due or its assumption no longer covers the work, get an answer before proceeding with that step.
- **Implement** it to the plan's specification, following the development guidelines below.
- **Test.** Write the tests the plan names and cover any missing behavior, edge cases and error paths that matter. Run the full suite. It must pass before the milestone is done. Record which revision you tested and what the run showed.
- **Check the real result.** Apply [Prove it works](../my-engineering-principles/references/prove-it-works.md) to the milestone, including any checks the plan omitted. For an app, Claude Code's built-in `/verify` can help exercise the feature.
- **Report** what changed, the checks and their results, decisions you made, and the owner and deadline of each remaining deferral.
- **Stop and wait for the user's review. Leave the milestone uncommitted** so the review covers exactly this milestone's changes. When the user approves it, commit it following their commit rules, then start the next milestone.

Scale this to the milestone. A genuinely small one (an isolated config or signature change) gets a brief version of each step, not manufactured ceremony.

### Stop immediately and report if

- Tests fail in a way you can't resolve cleanly.
- The implementation would need a hack, a workaround, or something the development guidelines forbid.
- A non-trivial deviation from the plan becomes necessary.
- A change would break existing callers, stored data, or a public API in a way the plan didn't already decide.
- A question comes up that the review phase didn't surface and that's the user's call, not yours.

Stopping to report is cheaper than finishing a milestone on a wrong assumption. When in doubt, stop.

## Development guidelines

- **Design.** Architect first: prefer a clean, coherent design over incremental patching, within the plan's scope. Don't over-engineer: no speculative abstraction or flexibility for needs that aren't real yet. Removing code is fine where the plan says to remove it. A change that breaks compatibility is a reason to stop (see the stop list above).
- **Architecture.** Clear module and API boundaries. Composition over inheritance. Single responsibility. Side effects isolated and explicit.
- **Code.** Follow the conventions already in this codebase, not generic ones. Descriptive names. Small, cohesive functions. Delete code you make unused instead of commenting it out.
- **Performance.** Reasonable efficiency: avoid needless allocations, repeated work, or O(n²) where O(n) is straightforward. Not a license to micro-optimize.
- **Error handling.** Fail fast with actionable messages. Explicit error types. Never put secrets in logs or error text.
- **Testing.** Test behavior, not implementation details. Cover edge cases and error paths. Keep tests deterministic. Match depth to risk: thorough where failure is costly, light where it isn't. Skip trivial tests written only for coverage.
- **Comments and rationale.** A comment says what the reader can't see in the code: an outside constraint, an invariant, or what breaks if the line changes, in one or two sentences. The rationale for a decision is one clause there ("clamp to 100: the upstream API rejects larger values"); the alternatives, the argument, and the history go in the commit message. Never narrate the change in a comment. Remove stale comments, and shrink ones that break these rules even if you didn't write them.
