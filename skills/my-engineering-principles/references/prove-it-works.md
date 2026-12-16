# Prove it works

Check the result a user or caller would observe. A successful build, a recent modification time or a worker's report alone cannot establish that the behavior is correct.

- When the change has behavior someone can run, run it the way a user would, and look at what it actually does.
- Check side effects too, such as files written, rows inserted or messages sent. Use a test double or sandbox for external effects. Do not send real messages to verify delivery. Before a write, deploy or job on a shared system, show the exact command and wait for the user's approval.
- Don't trust a dry-run or test mode by its name. Observe what it actually skips: some still touch the network or write files.
- Read the actual value, not a cached or derived copy of it, which can be stale.
- When work was delegated, review its actual diff or output, not its summary.
- When a check fails unexpectedly, suspect the check before the system. When it passes too easily, suspect it too.
- A new check, test, or validator counts only after you've seen it fail on a known-bad input. A check that has never failed may not be checking anything.
- For new behavior, derive the expected result independently from a requirement, a known input or a reference implementation. A total can match the sum of its lines when every line is wrong. For a change that should preserve behavior, compare with the result before the change.
- Prefer a check you can [script and rerun](script-the-work.md). Keep the command and the lines that show the result for the reviewer.
