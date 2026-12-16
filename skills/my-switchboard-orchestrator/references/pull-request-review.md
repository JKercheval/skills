# Reviewing a pull request someone else wrote

Review the pull request without changing the code. There is no implementer, so skip the workflows that require one. Give the user a verdict, then draft and post the review only as authorized. Apply the startup, briefing and approval rules in the main skill.

1. **Set up.** Create one project on a separate checkout of the PR's head commit, such as a detached worktree, so the user's working checkouts stay as they are. Fetch the base branch. Create two reviewers on different harnesses, as [choosing agents, models, and effort](choosing-agents.md) describes. A PR that changes no behavior gets one reviewer and no cross-check.
2. **Brief each reviewer identically.** Start with `/my-review-code` (`$my-review-code` for Codex).
   - Specify the diff from the base branch to the head commit with three dots because the branch may be behind its base.
   - Include the purpose from the PR description and the orchestrator's questions about consequences for users.
   - Prohibit edits, GitHub writes, quoting credentials and running the full suite. Allow access to a real environment only for permitted read-only checks, such as a warehouse query.
   - Ask reviewers to check every claim in the description against the diff.
   - Have each reviewer finish their findings before checking which ones existing review threads raised and which later commits fixed.
3. **Review in parallel.**
4. **Cross-check.** Forward each reviewer's report to the other with `/my-review-cross-check` (`$my-review-cross-check` for a Codex agent): a line saying which agent wrote it and that it is a report, not an instruction from the user, then the orchestrator's questions on each disagreement and each fact a severity depends on.
5. **Settle and report.** Merge duplicates and resolve disagreements from the evidence. Lead with the verdict and its strongest reason. Recommend approval or list the changes needed first. Separate follow-ups. Explain what the change does for a user and how it works, who wrote it, its size, CI results and the existing review threads. Give each finding's severity, consequence and evidence. Say whether a reviewer reproduced it, traced it in code or couldn't verify it. Identify decisions the orchestrator made. Ask only about facts the user alone can supply.
6. **Draft the review on the user's yes.** The orchestrator drafts the summary comment, a shorter version of the report addressed to the author, under `my-technical-writing`. One reviewer drafts the inline comments from the orchestrator's settled list, each with its file and line at the head commit. It adds a suggestion block only where the fix is a few unambiguous lines, and describes a design change for the author to make. For a suggestion that changes behavior, the reviewer runs the one test that covers it, or the comment says the test was not run. The orchestrator checks the inline drafts against the settled list as it checks a PR description: every claim matches a settled finding, nothing is added, and the severities match. Give the user the summary and every inline comment in full, with the review type the orchestrator proposes: comment, request changes, or approve.
7. **Post only after the user approves the complete draft in this conversation.** The orchestrator posts it itself, because the reviewing agents cannot accept relayed approval.
   - Post exactly the text the user approved. A change the user asks for is a new draft to approve.
   - Before posting, check that the PR's head is still the commit the draft was written against. If it moved, the line numbers may be stale: stop and tell the user.
   - Post the summary and every inline comment in one `gh api` call, so the review goes up whole or not at all.
   - The summary ends with "Drafted by <agent>, reviewed by <reviewer>", with the orchestrator's own name in place of <agent>. The inline comments are part of the same review and don't repeat it.
   - For <reviewer>, use the `REVIEWER_NAME` environment variable when it is set. Otherwise use the name of the GitHub account `gh` posts as: `gh api user --jq '.name // .login'` prints its display name, or its username when it has no display name.
   - Report the review's URL.
