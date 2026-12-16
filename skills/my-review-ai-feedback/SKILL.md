---
name: my-review-ai-feedback
description: Checks AI review findings against a plan or code change. Reports which claims hold, which are refuted, what remains unverified and who owns each decision. Use when the user invokes /my-review-ai-feedback or $my-review-ai-feedback.
metadata:
  short-description: "Deciding what to do about reviews written by AI agents. Checks each finding against the code or plan, and says whose decision each one is."
  example: "/my-review-ai-feedback reviews.md"
disable-model-invocation: true
---

# Evaluate AI review feedback

Evaluate reviews of an implementation plan, project plan or code change. Explain the consequences to the engineer and give the implementer enough detail to act on the decision.

**The reviews.** If the user gave file paths, read the reviews from them. If they pasted or forwarded reviews, now or earlier in this session, use those. With none, ask.

**Don't change anything yet.** Share this analysis before implementing anything.

## Separate correctness from scope

Verify each claim independently. Effort cannot refute a defect, and a confident reviewer can be wrong. Recommend the technically sound fix. The engineer decides whether to change scope, reorder milestones or ship a user-facing improvement before an internal redesign. Explain the consequences of deferring a fix.

## Check every point

Before forming an opinion on a finding, check it against the actual code or plan. Read the code path or plan section it refers to, and cite it. For a claimed bug, show it where you can: a failing input, a one-off command, a single test, or a short script. Don't run the test suite, linters, or type checkers. Each finding's assessment then starts with one of:

- **Confirmed:** the evidence shows the reviewer is right.
- **Refuted:** the evidence shows the reviewer is wrong. Say what shows it.
- **Couldn't check:** say what would settle it. Never drop a finding because you couldn't check it.

## More than one review

If you're given several reviews, for example from two tools:

- Merge duplicate findings, name the reviewers who raised each one and check their assumptions against the evidence.
- Where reviewers disagree, say so, and say which side the evidence supports.

## Who owns the decision

Tag every finding:

- **Agent's call.** Make the technical recommendation yourself when it follows from correctness or consistency with the codebase. For example, replace repeated state updates with one idempotent helper. Choosing the fix does not authorize an edit.
- **Engineer's call:** affects what the system does, what users experience, what's in scope, or when it ships. There's a recommendation, but the call belongs to the engineer because it's a product or priority judgment, not a purely technical one. For example: surface parser warnings in the UI now, or defer them to a later milestone. A fix that would break existing callers, stored data, or a public API is always the engineer's call.

If a finding involves both a technical fix and a scope or user-facing decision, tag it **Engineer's call**. Explain the decision the engineer owns and specify the technical fix. A purely technical choice stays the agent's even for a large change.

## Output format

For several decisions, start with a table. Put decisions the engineer needs to make first.

| Topic | Category | Owner | Assessment | Recommendation |
|---|---|---|---|---|
| Showing parser warnings would change what users see. | Design | Engineer | Confirmed | DISCUSS |
| Reopening a project duplicates conversations. | Correctness | Agent | Confirmed | ACCEPT |

For one decision, omit the table. Give the same information in the finding. Use ACCEPT, REJECT, MODIFY or DISCUSS for the recommendation.

Give each distinct issue one section, in this form:

```
### [Descriptive topic name] | [Category] | [Owner: Engineer's call | Agent's call]

**For the engineer:**
- **What's wrong and why it matters:** in terms of system or user behavior, not code mechanics. Lead with the impact. Someone who knows the domain but not this codebase should finish this line understanding what breaks (or improves) and why it deserves their attention. Not "the dedupe check misses because ids are regenerated at parse time", but "reopening a project shows the user the same conversation twice; the fix de-duplicates so it doesn't."
- **Honest assessment:** Confirmed, Refuted, or Couldn't check, with the evidence. Then your independent take: is the feedback actually right? Say so plainly, including when the reviewer is wrong, overreaching, or has misjudged severity. Name which reviewers raised it, if there are several.
- **The decision:** if Agent's call, state the call in one line and move on. If Engineer's call, frame the tradeoff functionally: what's gained, what it costs, and, if it could be deferred, what shipping without it means for users or the system. Not "M2.6 vs M2.7" (unanswerable for the engineer) but "users keep hitting X until this is done" (answerable).
- **Recommendation:** ACCEPT | REJECT | MODIFY | DISCUSS

**Implementation detail** (the engineer may skip; leave it out for a finding you recommend rejecting):
- **Technical detail:** the precise mechanism: files, call sites, the actual defect or pattern. Keep the original review's specificity here. This is the implementation record and the place for full technical depth.
- **Proposed change:** specifically what changes. Reference files and functions for code reviews, and plan sections and milestones for plan reviews.
- **Testing:** which existing tests need updating, and which new tests meaningfully cover this (behavior, edge cases, error conditions, not implementation details). For a plan review, how the plan's evidence of done should change.
- **Open questions** (if any): what genuinely needs clarifying before this can proceed.
```

- For a refuted claim, show what disproves it. A refutation needs no fix or test plan.
- For a claim you couldn't check, name the missing evidence and any question that has to be answered before implementation.

Categories:

- **correctness:** bugs, wrong behavior, logic errors.
- **design:** architecture, patterns, abstractions, API shape, milestone structure.
- **cleanup:** naming, style, dead code, simplification.
- **testing:** missing tests, test quality, coverage gaps, weak evidence of done.
- **security:** vulnerabilities, input validation, auth, data exposure.
- **performance:** efficiency, unnecessary work, scaling.
- **other:** doesn't fit the above.

For any rejection, explain why the suggestion would not improve the design or identify the explicit scope decision. Keep rejected findings and reasons for the [follow-up review brief](../my-review-followup/SKILL.md). Reopen a settled decision only if new evidence invalidates it.
