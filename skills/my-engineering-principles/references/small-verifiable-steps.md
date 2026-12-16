# Small verifiable steps

When work takes more than one change, break it into small steps that each end in a state you can check, and don't start the next step until the current one passes.

**Why:** A break caught at the step that caused it is cheap to find. A break found after a batch of changes is buried, and more work has been built on top of it.

- **Put foundations first.** If something helps every later step (test setup, shared types, a baseline measurement), do it before the features that depend on it.
- **In a sweep of similar edits,** check each change before making the next.
- **When the goal is to change a number or an existing behavior, capture a baseline first,** so the check reads "before versus after".
- **Keep each commit independently testable.** Run a regression test against the unfixed code and save the failure as evidence. Commit the test with the fix once it passes. Commit setup separately when it works on its own.

Related: [prove it works](prove-it-works.md), [script the work](script-the-work.md).
