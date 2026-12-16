# Planning and investigation

List the questions whose answers could change the plan in dependency order. Tell the user which ones evidence could settle and which require their judgment. Assign each question to one agent to read the code, run an experiment or measure. Use forks for independent questions.

## Decisions in plan mode

Manage agents within the limits in [working with agents](working-with-agents.md). Assign each question to an investigator. Authorize commits to the working branch for the reviewed plan or findings, or to record findings before compaction.

The orchestrator decides a question itself when the evidence settles it. Record the answer in the plan and report it. The plan can set values such as a batch size when they affect only cost or speed within agreed limits. Record the value and reason. A setting that changes what a user receives or is promised needs the user's decision.

Keep each question visible until the user answers or defers it. Give the options, recommendation and consequences. Pause only the work that needs the answer.

Record any agreed deferral with the working assumption, owner and deadline. Allow work that fits the assumption. Stop before the deadline or the first step that needs a different answer, whichever comes first.

## Agree on the problem and solution

Before an implementation plan, have an agent write an alignment doc once the user has settled the choices it needs. This proposal describes the problem, the solution and its behavior in difficult cases. Start the brief with `/my-alignment-doc` (`$my-alignment-doc` for Codex), then the path of the plan file or a separate file for several plans. Give the problem in the user's words. Distinguish user decisions, suggestions and topics nobody discussed.

Read the file and have the writer correct any conflict with what the user said. The user reviews the file itself, so skip a separate agent review round. Link the file, list open questions, explain the tradeoff most likely to change the user's decision and say whether the project needs a design doc and why. Have the same writer incorporate the user's changes. Wait for agreement on the text.

## Decide whether to write a design doc

Use a design doc when components or plans must agree on a contract or stored data, or a design choice would be hard to reverse. Otherwise proceed to the implementation plan.

After agreement on the alignment doc, start a brief with `/my-design-doc` (`$my-design-doc` for Codex), then the design and alignment paths. Supply the technical decisions, their owners, reasons and evidence. The document defines the parts, their responsibilities, contracts and stored data.

Run [the review loop](review-rounds.md) on the design doc before the user reads it. Reviewers check claims about the current system against the code and check that the contracts work together. Apply the same limit on review rounds as for plans. Link the file for the user with open questions and the tradeoff most likely to change the decision. Have the same writer incorporate changes. Wait for agreement on the text before drafting milestones.

## Write and review the plan

Once the user has answered or explicitly deferred their decisions, start the brief with `/my-implementation-plan` or, for work beyond one codebase, `/my-project-plan`. Use `$` in Codex. Give the plan path, the paths to the agreed documents, and each decision, its owner, reason and evidence. A writer outside this conversation cannot tell a user's decision from the orchestrator's recommendation.

Read the plan on the user's behalf and run [the review loop](review-rounds.md) on it. In the first brief include settled decisions and reasons. Reviewers should reopen a decision only if they identify new evidence that invalidates it. Have them trace commitments from the agreed documents to milestones and tests. Bring any proposed change to those commitments to the user.

Settle technical choices. Bring the user unresolved disagreements and choices about behavior, scope, cost, security, other teams' commitments or changes that are hard to reverse. Give the options, recommendation and consequences. The user approves the summary of what the plan builds and in what order, plus the decisions brought to them. This approval does not cover every implementation detail.

## Progress reports

Report after each round of investigation and any review round that changes a decision or open question. Explain what the evidence settles. Give the options, recommendation and consequences for each open decision. Say which work depends on the user's answer and how much account usage is left.
