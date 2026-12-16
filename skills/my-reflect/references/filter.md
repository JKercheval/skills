# Filtering findings

Apply every criterion to every finding. A finding becomes a proposed edit only if it passes all of them.

Merge duplicates and put the edits that prevent the most consequential mistakes first.

- **Durable:** still true in six months, after paths, commit hashes, tool versions, and code have changed.
- **Specific:** broad enough to apply across tasks, precise enough that a future agent recognizes when to use it. Reject platitudes ("write good code") and one-off facts ("this skill's description is 175 characters").
- **Changes a decision:** a future agent would do something differently because of the edit, not just read more text.
- **Existing home first:** propose a new skill only when no existing skill or file is a real home, the pattern recurs, and the topic deserves its own skill.
- **Evidence.** Check the cited exchange even if several reviewers agree. Keep a supported finding from a single reviewer.
- **The session used the target.** Check which files or tools the session used. For a missed skill, check its name, mode and visibility before proposing an edit. An abbreviated transcript alone cannot establish that the agent skipped a skill.
- **Not already covered:** read the target before accepting. If it already says this clearly and prominently, reject the finding: the problem was following it, not the text. If the guidance exists but is buried or easy to skip, propose moving or rewording it, not adding a second copy.
- **A mechanism beats prose:** if a lint rule, script, check, test, or validator could enforce the lesson, put it in the backlog as that mechanism, not in a skill as text (see [encode lessons in structure](../../my-engineering-principles/references/encode-lessons-in-structure.md)).

## Examples

Drop, because they go stale:

- "The linter at commit bd91aa7 estimates tokens as characters divided by 4."
- "This skill's description is 175 characters over the limit."

Keep, because they generalize:

- "Check whether the agent received the skill description before changing it to fix a missed invocation."
- "Scripts bundled with a skill need their dependencies stated, because the skill folder isn't a Python project."
