---
name: my-unslop
description: Tightens, edits or reviews existing prose against the user's writing rules. Use when asked to tighten a paragraph, clean up a draft, unslop text, critique wording, check an answer for AI writing patterns or rewrite a previous reply. Preserve the meaning and the author's uncertainty. For feedback on the substance of a proposal, assess the proposal itself.
license: MIT. Adapted from pstack by Lauren Tan. See sources/pstack-LICENSE.txt in the skills repo
metadata:
  source: "cursor/plugins pstack/skills/unslop @ 12d587d"
  short-description: "Cleaning up or reviewing existing text against the writing rules, or redoing the agent's last reply when it broke them."
  example: "Clean up this paragraph: ..."
---

# Unslop

Read "How to write" and "How to talk with me" in the current global instructions. Apply them to the passage the user supplied or named. If the user refers to your last reply or document, use that text.

## Choose the requested action

- For a review or critique, identify each problem and propose a specific fix. Leave the original intact, even if you wrote it.
- For an explicit rewrite, return the revised text. Invoking this skill with no arguments is a shortcut to rewrite your last reply.
- If the user says they dislike your wording without requesting a rewrite, explain what you meant and offer a version to discuss before redrafting.
- If the user supplied their own writing for feedback without requesting edits, give a review of the wording. If they asked about the proposal's merits, address that question.

## Scan the text

Scan the text for the two faults that "How to write" opens with, and for the mechanics. The forms that slip through most:

- A phrase that makes the reader guess what it means. Ask what the writer would say if the reader asked "what do you mean?".
  - a slogan, an aphorism, a personified thing, a figurative verb, or an idiom the reader has to translate into what happens
  - a vague word ("a weak description"), a general word where the writer knows the specific one ("tell" for "suggest"), or a word that makes the reader ask "why that word?"
  - a general sentence built on a placeholder word that the next sentence fills in
  - a sentence that doesn't say the point: it leads up to the point with a story, describes it by its effect on someone, or takes one of the forms listed under "State each point directly"
  - "it", "this", or "one" where the reader needs the noun, and one thing called by several names
  - a fragment, a dropped article, an arrow chain, or a table cell where the reader needs the full sentence
  - a row of short sentences where one fact causes or explains the next
  - "never ... unless" where "only if" says the same thing
  - a list that reads as complete and is not
  - the present tense for something that is only proposed
- Words that add nothing to what the reader understands or decides.
  - filler, chatbot phrases, stacked hedges, and closing summaries
  - inflated words, and "serves as" for "is"
  - "not just X, but Y" and forced groups of three
  - narration of the text itself or of routine steps the reader would assume ("this section covers", "I reread the file")
  - detail the reader would assume or won't use, such as the checks that passed before a commit
- Mechanics: em dashes, curly quotes, emoji, bold that marks nothing essential, and a first sentence that is not the answer or the point.

When the text is in a file, or you can write it to one, also run the [phrase check](scripts/check_phrases.py): `python3 <skill-directory>/scripts/check_phrases.py <file>`. It prints each phrase from the [phrase list](references/ai-phrases.tsv) that it finds, with its line, column, and what to write instead. It skips code and text in double quotes. A hit is a sentence to reread, not a required change: fix it when the phrase stands in for a fact, a number, or the point, and keep it when it is the exact term, such as a document title. When the fix needs a fact the text doesn't contain, such as a time or a count, don't replace the phrase with another general one ("blazing-fast" with "fast"): ask the author for the fact, or mark the gap in the text, such as "[read time?]", and say so in your reply.

## Check the edit

Read the passage from the intended reader's perspective. If two readings are plausible, use the surrounding facts to resolve the ambiguity. For example, "retry twice" could mean two attempts in total or two more after the first. If the source doesn't establish the count, flag the ambiguity.

Keep the author's meaning, tone, conditions and degree of certainty. Check the revision against the original for lost qualifications and new claims. Leave sentences that already work alone.
