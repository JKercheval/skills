---
name: my-technical-writing
description: Writes documents for readers who haven't seen the conversation. Use when writing or substantially revising documentation, a README, design doc, plan, ticket, review write-up or commit message. For PR titles and descriptions, use my-pr-description.
license: MIT. Sentence and document-type rules adapted from pstack by Lauren Tan. See sources/pstack-LICENSE.txt in the skills repo
metadata:
  source: "cursor/plugins pstack/skills/my-technical-writing @ 12d587d, merged with the user's agent-to-human-explanation rules"
  short-description: "Writing for readers who did not see the conversation, including documentation, plans, design docs, tickets, reviews and commit messages."
  example: "Write a README section on how to run the tests."
---

# Technical writing

The writing rules in your global instructions, under "How to write", apply to every document. This skill adds what only documents need.

**The test:** read each sentence as someone who has never seen this conversation or the system. If a sentence makes sense only after the reader has read the details below it, add the detail it depends on to the sentence.

## Choose a structure for the reader's task

For a proposal, plan, review or pull request, use the structure specified by the relevant skill. Keep the agreed proposal, implementation steps and verification criteria together when the plan calls for them.

For documentation, choose one purpose per section. A README can include setup instructions, a command reference and an explanation of the design.

- **Tutorial.** Say what the reader will build. Give a visible result for each step and link to longer explanations.
- **How-to.** Name the task, such as "How to rotate the API key". Give the steps for the common case and describe when to take another path.
- **Reference.** Present facts, options, limits and errors in the order readers will look them up. Generate the reference from code where possible.
- **Explanation (understanding and why).** Explain the context, constraints, alternatives and reasons for a design choice. Distinguish judgments from facts.

## Rules only documents need

- In documentation for an existing system, describe how it works today. Include history where the change itself matters, such as in a commit message, changelog or investigation.
- In a document that tells the reader what to do, such as a tutorial or a how-to, talk to the reader as "you".
- Write instructions as commands. Put the condition before the instruction: "To delete the file, run `rm`." Put the common case first.
- Mark a table of values that don't exist yet as illustrative.

## Commit messages, tickets, and TLDRs

Follow the commit message rules in the global instructions. Explain what changed and why, including the reasons for decisions a future maintainer might question.

Match a ticket introduction or short summary to its subject.

- For a shipped change, describe what the system now does, the problem it fixes and what a user will notice. Identify behavior that stayed the same when readers might expect it to change.
- For a proposal, describe the problem today, give a concrete instance and explain what would change. Identify decisions still open.
- For an investigation, lead with the best-supported finding and its uncertainty. Say what evidence would settle an open question.

## Final pass

Reread the document, or the part you added or changed, against "How to write" in the global instructions before you send it. If the document is a file, run the [phrase check](../my-unslop/scripts/check_phrases.py) on it, `python3 <skills-directory>/my-unslop/scripts/check_phrases.py <file>`, and reread each sentence it reports.

## Example

Before:

> Configuration of the proto import ratchet budget script parameters is performed via budget.json. Note that it's important to remember that running with --write, which updates the committed budget to reflect the current count, should only be done when lowering it. If exceeded, CI fails.

After:

> `budget.mjs` reads the committed budget from `budget.json` and counts the files that import protos. If the count exceeds the budget, CI fails. Run `budget.mjs --write` only to lower the budget.
