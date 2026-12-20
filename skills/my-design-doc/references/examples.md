# Example design docs

Two example design docs follow. The products and every figure in them are made up. Read them for the level of detail and the tone. Their shapes differ on purpose, because the shape of a design doc comes from its project. Copy the headings and the order of neither. Each example names its alignment doc by title. In a real design doc, that title is a link to the alignment doc's file.

## A design with new stored data and a migration

This one has a table of the parts, because five parts are involved and each needs the same two facts. It names two rejected designs next to the choices they lost to, it says which figure is not known and what would measure it, and it has one open question.

> # Design: archive build logs after 30 days
>
> This is the design for the alignment doc "Keep build logs searchable for 30 days, then archive them", which says what would change for customers and why.
>
> A new archive job would copy each build's log from Kiln's Elasticsearch cluster to one compressed file in file storage, 30 days after the build finishes, and would then remove the log from the cluster. The builds table would record where each log is, and the log service would read that record to fetch a log from the right place. We chose one file for each build and an explicit record of its location because, with both, the log service would open an archived log with one read of file storage.
>
> ---
>
> ## The parts
>
> | Part | Responsible for | What would change |
> |---|---|---|
> | Search cluster | Holding and searching the logs of recent builds. | It would hold about 30 days of logs, where it now holds four years. |
> | File storage | Holding archived logs. | It would be added, and it would hold one file for each build. |
> | Archive job | Moving a log from the cluster to file storage. | It would be added, and it would run every hour. |
> | Builds table | Recording where each build's log is. | It would get a column, `log_location`, with the value `cluster`, `archive`, or `deleted`. An existing build would start as `cluster`, or as `deleted` if its log has already been deleted. |
> | Log service | Returning, searching, and deleting logs for the app and the API. | It would read `log_location` before it fetches a log, and it would set `log_location` when it deletes one. |
>
> The column name `log_location` and its three values are commitments, because the archive job and the log service both read them. The layout of the archive file is left to the plan, with one requirement: the file would hold every field the cluster holds for a log line, so that an archived log would render the same and could be loaded back into the cluster.
>
> We considered one file per customer per day, which would cost less to store. Opening one build's log would require reading that customer's logs for the whole day. We chose one file per build to limit each read to the requested log. We would reconsider the cheaper layout if a test with representative logs showed it met the target of opening 95% of archived logs within 3 seconds.
>
> We also considered leaving out the column and having the log service ask the cluster first and file storage second. Every archived log would then cost two reads, and a log that is missing from both places would look the same as a log that was never written.
>
> ## Archiving one log
>
> For a build that finished more than 30 days ago and whose `log_location` is `cluster`, the archive job would do four things in order:
>
> 1. Write the log to its file.
> 2. Read the file back and compare it with the cluster's copy.
> 3. Change `log_location` from `cluster` to `archive`.
> 4. Delete the log from the cluster.
>
> This order would keep a log from ever being in neither place. If the job stops after step 1 or 2, the log would still be served from the cluster, and the next run would write the file again. If it stops after step 3, the log would be served from the file, and the cluster would keep a copy that nothing reads. The next run would delete that copy, because the job would also look in the cluster for logs whose `log_location` is `archive`.
>
> If the archive job stops, older logs would stay in the cluster and storage costs would stop falling. Search would still cover only the last 30 days, so customers might not notice. An alert would fire if a log older than 32 days still had `log_location` set to `cluster` after the initial migration.
>
> ## Reading, searching, and deleting
>
> The log service would fetch a log from the place that `log_location` names. If file storage does not answer, the log service would return an error that the build page shows as "This log is temporarily unavailable", and it would not try the cluster.
>
> Search would filter on the time the build finished, and its results would not depend on which logs the cluster holds. A log that is 31 days old and still waiting for the archive job would therefore not appear in results, and `searchable_from` would always be 30 days before the request.
>
> The retention job that deletes logs for customers calls the log service today, and it would not change. To delete a log, the log service would first set `log_location` to `deleted`, and it would then delete the log from both the cluster and file storage. Step 3 of the archive job would change `log_location` only if it is still `cluster`. If it is not, the job would delete the file it wrote. A deletion would therefore win over an archive that is under way, whichever of the two finishes first.
>
> ## Moving the existing logs
>
> The same archive job would move the existing logs, oldest first. It would need a limit on how many logs it deletes from the cluster each hour, because deleting from the cluster competes with customers' searches. How high that limit can be is not known. Before the plan is written, we would measure search response times on a copy of the cluster while deleting at several rates. The three weeks in the alignment doc assume about 50,000 logs an hour.
>
> Going back would mean loading archived files into the cluster again. That would be a second job, built only if it is needed, and the requirement on the file's contents is what keeps it possible.
>
> ## Open question
>
> **Should the job delete existing logs from the cluster as it archives them, or only after every existing log has been copied and checked?** The recommended answer is to delete as it goes. The cost would start to fall in the first week, and step 2 would check each log before anything is deleted. The strongest reason for waiting is that going back would need no second job until the last day, because the cluster would still hold every log. Waiting would keep the full monthly cost until the copying is done and a separate pass of deletions has finished, and how long that pass would take is not known until the deletion rate is measured. With that answer, steps 3 and 4 would run for the existing logs only in that final pass, and the alignment doc's statement that customers would see old logs become archived gradually would change.

## A design for one flow through several parts

This one has no headings and no table. It follows one event through the parts, because the order of the steps is the design. It says which of its claims come from documentation and how they would be tested, and it has no open question.

> # Design: payment status from the provider's webhooks
>
> This is the design for the alignment doc "Show an order as paid within seconds".
>
> Tessel reads each payment's status from the payment provider every 5 minutes. We propose a webhook endpoint that would store each event the provider sends and answer at once, and a worker that would apply the stored events to payments. The existing poller would stay, run once an hour, and apply what it finds through the same operation as the worker. We chose to store an event first and apply it afterwards because the provider sends an event again when the answer takes more than 5 seconds, so a slow update would otherwise cause repeated deliveries.
>
> ---
>
> A payment that settles would be handled in four steps:
>
> 1. The provider would send a `payment.settled` event to the webhook endpoint.
> 2. The endpoint would check the event's signature, store the event, and answer. It would do nothing else. It would store an event of any type, so that the provider never sends an event again because Tessel did not recognize it.
> 3. The worker would read the stored event and call a new operation of the payments module, `apply_status`, with the payment's id, the new status, and the time the provider recorded for the change. The worker would skip an event whose type it does not handle.
> 4. For a new settlement, `apply_status` would update the payment and mark its order paid in one database transaction. The poller's own code does both today, and that code would move into `apply_status`.
>
> The payments module would be the only part that changes a payment's status. Two of its rules exist because of how the provider delivers events:
>
> - The provider can send the same event more than once. The endpoint would store an event once for each of the provider's event ids, so a second delivery would change nothing.
> - Events can arrive out of order. The payments module would store the provider's timestamp with each status. Once a payment has a timestamp, `apply_status` would accept only a later change. For a payment without a timestamp, the worker would first fetch the provider's current status and timestamp and apply them through `apply_status`. If that lookup fails, the event would stay queued. The worker would then apply the queued event only if it is newer. An old `payment.pending` event could therefore never undo a settlement the poller had already recorded.
>
> The provider documents the 5-second timeout, repeated deliveries and out-of-order events. We have not observed them yet. Before writing the plan, we would test duplicate and out-of-order deliveries in the provider's sandbox. We would also start with a settled payment that has no timestamp and deliver an older `payment.pending` event first. The payment must stay settled and the order must stay paid.
>
> The poller would call `apply_status` too, with the time that the provider's status API returns for the change. A payment whose event never arrives would therefore still be marked, at most an hour late, and both paths would follow the same rules. We considered removing the poller. According to its documentation, the provider stops sending an event after three days of failed deliveries, so after a longer outage of the endpoint nothing would find the payments that were missed.
>
> Keeping the poller has a cost. It would hide a webhook that has stopped working, because orders would still be marked paid, up to an hour late. An alert would therefore fire when a call from the poller changes a payment, which would mean that no event had changed it first.
>
> The endpoint would be the first part of Tessel that the provider can call. It would reject any request whose signature does not match the provider's secret, and it would accept only events, so a caller could not set a payment's status directly.
>
> The change would be released in three steps:
>
> 1. The endpoint would store events, and the worker would not run. The poller would use `apply_status` to record the provider's timestamp with each status it reads. For a week, a report would compare the stored events with what the poller found, to confirm that the provider sends an event for every change the poller reads.
> 2. The worker would run, and the poller would still run every 5 minutes.
> 3. The poller would run once an hour.
>
> Going back from step 3 would mean setting the poller to 5 minutes again. Going back from step 2 would mean stopping the worker. The stored events would stay for the worker to apply later. To undo step 1, we would stop webhook delivery and keep the poller recording timestamps so that old events remain safe to replay.
>
> The operation name `apply_status` and its three inputs are commitments, because the worker and the poller both call it. The table that holds the stored events is left to the plan.
