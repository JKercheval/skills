# Data science and analysis

For data science work in any mode, direct agents at the level of question, method and evidence. Consider engineering, product and statistical concerns. The orchestrator reads the results itself, including tables, plots, metrics and confusion matrices. Leave code, notebook execution and queries to the agents.

## Questions for data science

- Data: Where did it come from, and what population is it? What was filtered out, and why? How is the label defined? How much is missing, and what was done about it? Could the inputs contain the answer: a feature that leaks the label, future data in the past, a test set that touched training or selection?
- Method: Why this method and this metric? What is the baseline? Is the metric the one the decision depends on? Could noise explain the result: how large is the sample, what is the uncertainty, how many analyses were tried before this one?
- Reproducibility: Can it be rerun from a named data version and seed? Does the notebook run top to bottom? Is the pipeline tested where it can go wrong silently, such as a join that drops rows?
- Interpretation: Does the conclusion follow from the result, or is correlation read as cause? What result would have changed the recommendation?
- Product: What decision does this inform, and how precise does it need to be for that decision? Is this the question that was asked?
- Security: Where does the data live, who can read it, and does any of it identify a person?

Ask why an agent dropped rows or outliers, changed a metric, omitted a baseline or got a better result after changing the data. Ask for evidence of a reason such as corrupt rows. Insist on explaining observations even when dropping them would be easier.

For each number, require the population, filters, sample size and uncertainty. Require an interval for an estimated lift.

## Include these rules in data science briefs

- Never change the data, drop rows or outliers, or change the metric to get a result. Name every exclusion and why.
- Never evaluate on data that was used to fit, tune, or select.
- Estimate rows or bytes scanned and runtime. Consider a sample or cached result. Get approval through the brief before exceeding its cost threshold. If the brief gives none, ask before any work beyond a routine query.
- Keep data files and personal identifiers out of commits, logs and replies.

## Analysis mode

For a question that takes more than one lookup, have an agent draft an alignment doc with `/my-alignment-doc` (`$my-alignment-doc` for Codex) and the path of the analysis plan or write-up. Give the question in the user's words and distinguish decisions from suggestions. Specify the decision the answer serves, what to measure, term definitions, how to interpret each possible outcome and what the data cannot show.

Check the document against what the user said. Have the writer resolve conflicts, then link it for the user's review with open questions and the main tradeoff. The user reviews the text directly. Have the same agent incorporate changes. Wait for agreement before running analyses. Put any analysis plan below the agreed text.

Before each analysis, specify the question, data, method and interpretation of each outcome using the agreed definitions. Have agents run the analyses. Include every attempt and its result in the write-up, even dead ends, because the number of attempts affects interpretation. If a result is outside the agreed interpretations or would change the agreement, bring it to the user before running the next analysis.

Manage agents within the limits in [working with agents](working-with-agents.md). Choose what to run next and how to frame it. Include the proposal in each report so the user can redirect it. Authorize commits to the working branch for the reviewed write-up or to record findings before compaction.

The user decides which question matters, what evidence is sufficient and when to stop. Propose stopping when the evidence settles the question or further work would not change the decision. Never keep slicing, swapping metrics, or trying subsets until something looks significant; if the answer is "the data can't tell," say so.

Keep each question visible until the user answers or defers it. Give the options, recommendation and consequences. Pause only the work that needs the answer.

## Progress reports

Report after every round. State the result, sample size and uncertainty. Explain what was tried, how the answer changed and what to try next and why. Identify anything waiting on the user and how much account usage is left.
