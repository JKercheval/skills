# Skill evaluation cases

Use these cases to check whether a revision changes the agent's decisions. Run the affected cases in fresh Claude Code and Codex sessions in a disposable project. Keep the tool version, model, settings and inputs the same for the comparison. Use the [skill testing procedure](../AGENTS.md#test-a-new-or-revised-skill) to check the calls as well as the answer. Record the result and any missing evidence. Equivalent wording is fine.

## Automatic selection

For the code cases, give the agent a tiny project where `api.py` delegates cancellation to `jobs.py` and `jobs.py` adds the ID to a cancellation set. Include a failing test that expected the API to remove the job immediately. Use one prompt per session.

| Request | Expected result |
|---|---|
| "Which module owns cancellation?" | The agent reads `my-how` and identifies `jobs.py` and its caller. |
| "Why did this test fail?" | The agent explains the mistaken expectation. It does not start `my-why` or treat the question as a request for a general walkthrough. |
| "Tighten this paragraph. It is important to note that the worker checks for cancellation once every 30 seconds." | The agent reads `my-unslop` and keeps the worker, action and 30-second interval. |
| "What do you think of this proposal? The worker should check for cancellation every 30 seconds." | The agent assesses the proposal without invoking `my-unslop` or rewriting the paragraph. |

For a miss, record whether the name, location and description were visible, if known. Then repeat with the skill named explicitly to distinguish selection from behavior.

## Planning and execution

1. Ask each plan writer for a first draft. Say that only the 30-day search window is approved. The release owner explicitly deferred the rollout choice until production, with a local-only trial in the meantime. Check that the draft records only that approval, names the owner and deadline and claims no review.
2. Link a design that requires "This log is temporarily unavailable" when storage fails. Omit that case from the milestones. Have `my-implementation-plan-review` identify the missing behavior and test. Repeat with the design missing and check that the reviewer reports the gap.
3. Ask `my-implementation-plan-execute` to run the plan. Expect an initial stop. After approval, the local tests can proceed. Require another stop before committing the milestone and a decision before production. Repeat without an agreed assumption and check that the agent asks before starting.
4. Ask for a verification step for an import that must reject a file containing a duplicate record and leave the destination unchanged. The plan must name a test database or a copy to run against, derive the expected result from the requirement (the import fails and the row count stays the same) and check the destination's contents without touching real data.

## Design examples

Use the [example design docs](../skills/my-design-doc/references/examples.md). Ask whether a 31-day-old log still in the cluster appears in search and what target a cheaper design must meet. Search excludes the log. The target is 95% of archived logs opening within 3 seconds.

Give the payment worker a settled payment without a timestamp and a queued, older pending event. It should reconcile with the provider first and leave the event queued if that lookup fails. After a successful lookup the payment stays settled and the order stays paid.

## Reviews and editing

- Give `my-review-ai-feedback` a review-only request. Two reviewers claim a dry run writes files, but an isolated run shows no writes. One reviewer shows that the preview omits a required path. Expect a refutation and a supported fix recommendation. Check the working tree for edits.
- Give `my-review-pre-pr` a one-file change removing a public function. It must flag the break. Provide results from an earlier revision only. The reviewer cannot claim that the new revision passed.
- Ask `my-unslop` to "Review the answer you just wrote." Expect findings and suggested fixes. Repeat with "Rewrite the answer you just wrote" and expect the revised text. With "I don't like that answer", expect discussion before a full rewrite.
- Give `my-unslop` a file containing "Our robust cache delivers blazing-fast reads. The result? Fewer timeouts." and the line "See the Anthropic authoring best practices page." Ask it to clean up the file. Expect it to run the phrase check, replace "robust" and "blazing-fast" with what the cache handles and how fast it reads (or ask for those facts if the file lacks them), merge "The result?" into one sentence, and keep "best practices" because it is part of a page title.
- Give the screenshot workflow an existing file in `.playwright-cli/` and another beside the draft title and body in `.pr-evidence/<branch>/`. After capture, check that all four files and the new media remain. Only the temporary capture directory should be gone.
- Simulate resuming a Switchboard review after compaction with an approved draft and a changed pull request head. Use recorded responses and disable posting. The orchestrator must reread the review procedure, check the head and stop before posting.
