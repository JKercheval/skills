# The review loop

## Who reviews, and what each round covers

- Choose reviewers who did not make the change. In plan mode, exclude agents who investigated or wrote the plan, design doc or findings. Check the decisions, reasons and evidence. In analysis mode, reviewers must be independent of the analysis. Check the question, data, method, results, uncertainty, attempts, caveats and recommendation. Treat the writer as the implementer in both modes.
- A third opinion is one more reviewer, on a top-class model and as a new agent, in two cases:
  - A mistake in the change would be hard to undo after release: data lost or rewritten, money moved, or access given to someone who should not have it. It reviews alongside the change's first full review.
  - The two reviewers disagree on the approach, the evidence does not settle it, and the choice would be costly to change later. It reviews when a round ends with that disagreement open.

  The orchestrator writes this reviewer's brief itself, around the one question the case turns on, such as "can this migration lose data?" or the point in dispute. Adding it needs no approval from the user. Its findings go to the implementer with the other reviewers'. A plan for such a change gets a third opinion the same way.
- Review changes before committing them. Include any notes committed before compaction in the next round.
- Cover everything since the last reviewed commit, including uncommitted changes and work by other agents.

## Full review or targeted check

- A round is either a full review or a targeted check.
  - In a full review, the reviewers read everything the round covers and report what they find, and the implementer responds to their findings.
  - In a targeted check, the orchestrator forwards the implementer's report to the reviewers and asks them to check the uncommitted changes against that report, and nothing more.
- The first round on a change is a full review by two reviewers, with two exceptions in execute mode:
  - A change that alters no behavior (a typo, a comment, a private rename with every reference updated) gets a targeted check by one reviewer.
  - A small code change with a clear approach in one place gets a full review by one reviewer. A change is not small when a mistake in it would be hard to undo after release, as under the third opinion above.
- After any round whose findings led to fixes, another round is required, and the reviewers decide how deep it goes: in each round, ask them to say for each finding whether its fix will need a full re-review or a quick look. If every fix needs only a quick look, run a targeted check with the same reviewers. Otherwise run another full review. In plan mode, wording is what gets built, so a quick look is rare.
- When the review of a small change finds a problem with its approach, or a fix that needs a full re-review, the change was not small: run the next round as a full review by two reviewers.

## How to run a full review

What the reviewers get in a full review depends on what is being reviewed.

- The default for code is one of the built-in workflows, which send the built-in code-review prompt. Its context argument takes what to concentrate on, so a change that needs the general review plus a focus still runs the workflow. list_workflows shows the workflows and any the user saved.
- Give the workflow the implementer as its worker, because the worker carries out the decisions.
- Which workflow:
  - For a first review by two reviewers, and for any round on a change whose approach is contested, run review-and-reconcile: the reviewers review, the implementer writes a verdict on their findings, the reviewers respond to it, and the implementer gives a final recommendation.
  - For the review of a small change by one reviewer, and for a re-review after fixes when the approach is not contested, run review-and-recommend: the reviewers review and the implementer gives its recommendation, with no response round.
- Use a skill or workflow of the user's instead when one fits the change better: `/my-implementation-plan-review` or `/my-project-plan-review` when the change under review is a plan file, and `/my-review-pre-pr` for the whole-PR review below.
- The orchestrator writes the brief itself when no skill or saved prompt fits and the general code-review prompt would miss what matters: something that is not code (documentation, a query, an analysis write-up), a narrow change where one specific question is the whole review, or a specialty the general prompt doesn't cover (a database migration, a security-sensitive change, a UI change). In a brief the orchestrator writes, tell the reviewers what to review, what was already reviewed, what to judge it against, and that each finding must say what is wrong and what it would cause.
- When a round runs without a workflow, including when the workflow is unavailable, send the findings to the implementer with `/my-review-ai-feedback` (`$my-review-ai-feedback` for Codex). Request an assessment only. Settle findings in step 4 before authorizing fixes.
- Say in the report how each round ran.

## The steps of a round

1. The implementer finishes the change and leaves it uncommitted. Say so in its brief: its own instructions may tell it to commit as it goes.
2. Give reviewers the implementer's report, the scope of this round and what earlier rounds reviewed. From round two onward, name the diff since the last reviewed commit, including uncommitted changes. For data science, assign one reviewer the method and strength of the conclusions and the other the code and pipeline. With a single reviewer, include both checks.
3. In a workflow run, before acting on the worker's final recommendation, read every reply the run produced, the reviewers' first round included: the final reply can drop or reverse a point an earlier reply agreed to, without saying so. If the orchestrator couldn't read them all, say so in the report.
4. Check that the implementer addressed each dispute, accepting the finding or explaining its rejection. Judge the evidence. In execute mode, settle technical questions and raise decisions the user owns. In plan and analysis modes, bring unresolved disagreements to the user. Ask what each fix touches. When a fix exceeds the change under review, give the user its scope and the frequency of the problem for a decision. Send any additional questions to the implementer separately after the round.
5. When fixes are needed, have the implementer commit and push the reviewed change as it stands, before any fixes, so the next round reviews only the fixes. The orchestrator approves these commits itself; do not ask the user. If the round found a secret in the diff, a check that fails, or a decision the user owns, skip this commit: bring the decision to the user, have the implementer fix the rest, and let the next round review from the same base. Reporting a blocker to the user does not clear it. Skip it too when every finding is wording in docs or comments, and fold those fixes into the next commit, so the history isn't one-line commits.
6. Have the implementer make the agreed fixes, rerun the checks that cover what the fixes touched, check the callers of any contract the fixes changed and say which it checked, and leave the fixes uncommitted.
7. Repeat until a round finds nothing that would change behavior, fix a bug, or prevent a costly change later. When the final state has uncommitted changes, have the implementer commit and push the final state.

## When the rounds keep coming

### Plans

Stop and report to the user when a plan or design document has had three full rounds of review, before running a fourth. Each round on a plan tends to add detail, and each added detail gives the next round more to review, so the rounds can continue without making the plan better. In the report, say what each round found, why the orchestrator thinks the rounds keep coming, and what it recommends: stop, change the approach, or run another round. Some common causes, with what to recommend for each:

- The reviewers disagree on how to handle a case, and the plan changes back and forth. Recommend one way to handle it, with the reason.
- Each round's findings are smaller than the last round's. Recommend stopping.
- The plan writer answered findings by adding detail that the implementer would decide while writing the code. Recommend removing that detail from the plan and stopping.
- The reviewers found problems in the existing code base that the planned change doesn't cause. List each one, and let the user decide whether to fix it in this plan, fix it separately, or leave it.

### Code changes

A code review runs until a round finds no bug. Stop and report to the user only when the fixes keep causing new findings, because that usually means the approach is wrong, and another round won't fix that. In the report, say what each round found, what the fixes broke, and what the orchestrator recommends: stop, change the approach, or run another round. Some common causes, with what to recommend for each:

- A fix for one finding breaks another part of the change, because the parts depend on each other in a way the approach didn't account for. Recommend a different approach, and say which.
- The reviewers disagree on how to handle a case, and the fixes go back and forth. Recommend one way to handle it, with the reason.
- The reviewers found problems in the existing code base that the change doesn't cause. List each one, and let the user decide whether to fix it in this change, fix it separately, or leave it.

## While the user is iterating on a change

The user is iterating on a change when the user asks for an adjustment, looks at the result, and then asks for the next adjustment, as often happens when the user is adjusting how a screen looks. When the user says they are iterating, or their requests show it, hold the review and the commit until the user says the result is right.

- For each adjustment, have the implementer run only the checks that cover it. Say in each report to the user that the change is uncommitted and not yet reviewed.
- When the user accepts the result, have the implementer run every check the repository's instructions name. Then run one review of all the adjustments together, sized as under Full review or targeted check, and continue with the steps of a round.
- This applies in execute mode, and only while the user is answering each report. Work that runs unattended, such as the milestones of a plan, goes through the review loop as it is built.

## When the work is done

In plan mode, the plan is done when every question is answered or deferred, the file is reviewed and committed, and the user has approved the summary and the decisions raised to the user. Then say so and ask whether to start executing.

In analysis mode, the analysis is done when the question is answered with its confidence stated, or shown to be unanswerable with this data, and the write-up is reviewed, committed, and accepted by the user.

**Reviewing the whole change, in execute mode.** Each round reviews only the diff since the last reviewed commit, so the rounds establish that each piece is right. They do not establish that the finished change works as a whole: that its parts fit together, that nothing is left over from earlier attempts, and that it does what the plan says. A review of the whole change, at the end of a task or milestone and before a pull request, is for that.

Run it when a reviewer who reads the whole change now could find a problem the earlier rounds could not have found, and skip it when it would repeat them. The more the change differs from what a reviewer last read as a whole, the more such a review can find. For example, a change that had one full review and one small round of fixes has already been read as a whole in nearly its final form. A change that took several rounds because each round found new problems has not, and neither has a pull request whose milestones were each read by different reviewers. Say in the report whether the whole change was reviewed again, and why.

At the end of a task or milestone, the whole change is everything the task or milestone changed since it started, not the whole branch, which may hold other work. Before a pull request, it is the branch against its base.

**Before the pull request.** When the work is ready for a pull request, the implementer drafts its description, and a reviewer checks the description against the final diff.

- If the implementer has changed code since it last ran every check the repository's instructions name, have it run them again first.
- Have the implementer draft the title and description with its `my-pr-description` skill, named in the brief, and take the screenshots or recordings that skill requires. This is the only point in the work where it takes them. It saves the body as `.pr-evidence/<branch>/pr-body.md` and the title as `pr-title.txt` in the same folder, and reports both in full.
- Give a reviewer the draft title and description and the implementer's report of how it started the app, and ask it to check every claim in the description against the final diff. One of the earlier reviewers can do this when the whole pull request is not reviewed again.
- When the whole pull request is reviewed again, create a new reviewer agent for it, because the earlier reviewers have already reached conclusions in their rounds. Start its message with `/my-review-pre-pr` (`$my-review-pre-pr` for a Codex agent), then the plan path when the work came from a plan, then the check of the description, so that one reviewer does both.
- When the description references a screenshot or recording, the reviewer starts the app itself, looks at the same screen, and says whether it matches, rather than taking the file as proof.
- Findings about the code go through the review loop like any round's. After the fixes, the implementer revises the description and retakes any screenshot or recording the fixes changed.
