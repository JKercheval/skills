# Example alignment docs

Three example alignment docs follow. The products and every figure in them are made up. Read them for the level of detail and the tone. Their shapes differ on purpose, because the shape of an alignment doc comes from its project and not from whether the project is a product change or a technical one. Copy the headings and the order of none of them.

## A product change, as the opening part of a plan's file

This one is a few paragraphs with no headings. It has no open question, so it has no section for them. The plan's milestones are added below it after the approver agrees.

> # Undo for archiving a conversation
>
> **This document proposes an "Undo" bar for the support inbox, so that an agent who archives a conversation by mistake can restore it with one click. The agent currently has to find the conversation in the Archived view.**
>
> ---
>
> Support agents archive conversations by mistake, because "Archive" sits next to "Reply" in the inbox and takes effect at once. Last month agents reopened 1,240 conversations within a minute of archiving them, according to the inbox event log, and we read those as mis-clicks. We propose an "Undo" bar that would show for 10 seconds after every archive, so that a mis-click would cost one click to reverse.
>
> The only way back now is to find the conversation in the Archived view, and a conversation the agent does not find stays unanswered until the customer writes again. With the bar, clicking "Undo", or pressing Z when the cursor is not in a text field, would put the conversation back as it was, with the same position in the list, the same assignee, and the same unread state.
>
> The bar would behave as follows in three situations:
>
> - An agent archives several conversations at once. One bar would appear, and "Undo" would restore all of them.
> - An agent archives a second conversation while the bar is showing. The bar would then apply to the second conversation only, and the first would stay archived.
> - Archiving triggers an automation, such as a satisfaction survey sent to the customer. The automation would wait for the 10 seconds, and "Undo" would cancel it, so the customer would see nothing from an archive that was undone.
>
> Every survey would be sent 10 seconds later than it is now, because the automation that sends it would wait for those 10 seconds.
>
> We would not add undo to "Delete" or "Mark as spam", which already ask for confirmation. We would also leave the "Archive" button where it is. Moving it would prevent some mis-clicks, but agents have learned the current layout, and undo would remove the cost of the mistake without changing the layout.
>
> The 10 seconds, the word "Undo", and the Z key are commitments. The bar's position and appearance are left to the plan.

## A technical project that exists to move a number, as its own file

This one states the problem as a measurement, and it says which of its figures are estimates. The mechanism, file storage, is in the document because choosing it is what the approver agrees to. It has one open question.

> # Keep build logs searchable for 30 days, then archive them
>
> **This document proposes that Kiln's Elasticsearch cluster hold each build log for 30 days, and that older logs move to file storage. We estimate that this would cut the cluster's cost from $38,000 a month to about $8,500. Customers would lose search over builds older than 30 days.**
>
> ---
>
> Kiln's Elasticsearch cluster for build logs costs $38,000 a month, and the cost grows about 6% each month. Almost all of that pays for logs that nobody searches: logs of builds that finished more than 30 days ago are 91% of what the cluster stores, and they get 0.4% of the searches and 3% of the views. We propose keeping each log searchable for 30 days and then moving it to file storage, where it would still open from its build page but could no longer be found by search. We estimate that this would bring the monthly cost to about $8,500.
>
> ## Where the money goes
>
> The cluster holds four years of logs, and its cost depends on how much it holds, not on how often anyone reads it. The figures above come from the March infrastructure bill and 90 days of access logs. The $8,500 is an estimate at the provider's current prices: about $7,000 for a cluster that holds 30 days of logs, and about $1,500 for file storage.
>
> ## What would change for a customer
>
> An engineer who opens the log of a build from ten days ago would see no change.
>
> An engineer who opens a build from last October would see the same log, with the same timestamps and colors, after about 2 seconds. It takes under half a second now. A note above it would read "This log is archived. Search covers the last 30 days." Find-in-page and download would both work, because the whole log loads.
>
> Search, in the app and in the API, would cover builds that finished in the last 30 days, and the results page would say so. An API search would return the matches from the part of its date range that is still searchable. Whenever the range reaches back past the 30 days, the response would also include a `searchable_from` date, even when it has no matches. It would not return an error, so customers' existing scripts would keep running. The field name `searchable_from` is a commitment, because API clients would read it. The wording of the note is a draft.
>
> A script that ignores `searchable_from` could take partial results for the complete history, because a search that reaches back past the 30 days would return matches and no error.
>
> What customers would lose is search across older builds, such as finding the first build in which a flaky test failed. In the last 90 days, 61 customers ran a search like that.
>
> ## What would happen in three situations
>
> | Situation | What would happen |
> |---|---|
> | A build ran for hours, or was rerun. | The 30 days would count from when the build finished. A rerun is a new build, so it would have its own 30 days. |
> | A customer has set logs to be deleted after a number of days, or asks for a build to be deleted. | Deletion would apply to archived logs in the same way. Archiving would never extend how long a log is kept. |
> | File storage is unavailable. | The build page would show "This log is temporarily unavailable." Builds, live logs, and search would be unaffected. |
>
> ## Moving the existing logs, and going back
>
> The four years of existing logs would be archived oldest first, over about three weeks. A log would be removed from the search cluster only after its archived copy has been read back and matches, so no log would ever be in neither place. During those weeks customers would see old logs become archived gradually.
>
> This project would delete nothing. The archived files would hold everything needed to make the logs searchable again. Doing that for all of them would take about two weeks, and the old monthly cost would return.
>
> ## Why not delete logs older than a year?
>
> Deleting them would cut the cost by about 40%, where archiving would cut it by 78%. It would also remove logs that customers still open about 1,100 times a month.
>
> ## How we would know it worked
>
> Log storage would cost less than $10,000 in the first full month after the move, and 95% of archived logs would open within 3 seconds. A lower bill with archived logs that open slowly, or that have lost their timestamps, would not count.
>
> ## Open question
>
> **Should Enterprise customers get a longer search window?** The recommended answer is 30 days for everyone. Nine of the 61 customers who searched older logs are on the Enterprise plan, and a 90-day window for them would be a reason to stay on it. Against that, it would cost about $6,000 a month more, and the product would then behave differently by plan. With the longer window, the estimated cost would be about $14,500 a month, so the $10,000 target above would have to rise. The note, the results page, and the API documentation would each have to describe two windows.

## A technical change to how a system is built, as the opening part of a plan's file

This one has no measurement, and it says so. It says what would stay the same for the code that calls the changed part, the one situation in which a customer would see a difference, and how the system would run while the change is partly done.

> # Move the three older partner integrations to the shared HTTP client
>
> **This document proposes moving Courier's three oldest partner integrations to the HTTP client and retry code that its two newer integrations already share, so that all five handle a failing partner in the same way. A fix to the retry code would then apply to all five at once.**
>
> ---
>
> Courier calls five partner APIs, and its three oldest integrations use an HTTP library that has had no release in two years. Each of the three has its own retry code, so a fix to how one of them handles a failing partner does not reach the other two. We propose moving the three to the HTTP library and the retry code that the two newer integrations already share. Customers would see a difference only while a partner is failing, as described below.
>
> How often the older retry code causes a problem is not known, because the older integrations do not log their retries. The one case on record is last month's outage at the address-lookup partner. The two newer integrations paused between retries and recovered. The label integration, which is one of the older three, retried without a pause until an engineer restarted it.
>
> Code that calls an integration would not change, because each integration would keep its functions, their arguments, and what they return. Each integration would also keep its current timeout. Two behaviors would change to match the newer integrations. A failed call would be retried three times with a growing pause, where it is now retried without a pause until it succeeds. Each retry would also be logged.
>
> A customer who prints a label while a partner is failing would get an error within about a minute, because the call would stop after its third retry. The page now waits until the partner recovers.
>
> A call that creates a shipment is not retried now, because a repeated call could create a second shipment, and that would stay as it is.
>
> The integrations would move one at a time, each in its own release, starting with the label integration. Between releases the two libraries would run side by side, as they do now. A move could be reversed by reverting its release, because none of them changes stored data. After the third move, the older library would be removed from the project, and a new integration could be written only against the shared one.
>
> The limit of three retries, and the error within about a minute, are commitments. The length of each pause is left to the plan.
