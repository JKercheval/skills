# Boki: 148 AI words, phrases, and writing patterns to avoid

- Article: https://www.boki.io/blog/ai-phrases-to-avoid
- Author: Linda Uchenwoke. Published 2026-12-09. Read on 2026-12-20.
- Form: a blog post, not a skill repo. It lists 148 phrases in seven groups (overused words, openers, filler, hype, corporate cliches, sentence patterns, conclusions), each with what to write instead. It says a word alone doesn't show that text is AI-written, and that a phrase is a problem when it repeats or replaces information the reader needs.

## What was taken

| Part of the article | Decision | Where it went |
|---|---|---|
| The phrase lists | Adapted. Kept the phrases that occur in engineering writing and dropped most marketing calls to action. Rewrote the advice for each. The list is not in the global files, because it would add about 6 KB to every session and the plain-word rule in `global/style.md` already covers most entries. The pstack `unslop` port also dropped banned-word lists | `skills/my-unslop/references/ai-phrases.tsv`, read by `skills/my-unslop/scripts/check_phrases.py`, which `my-unslop` and `my-technical-writing` run |
| Sentence patterns that `global/style.md` did not cover | Ported as rules: the variants of "not just X, but Y", a question or lead-in that holds back the point, a one-sentence paragraph for effect, a passive that hides who found something, and a point repeated in later sections | `global/style.md`, "Mechanics" |
| Repeated sentence openers and sentences of equal length | Skipped. A regex can't judge them, and the global rules already ask for joined sentences where one fact explains the next | |
| The `deslop-reviewer` skill (hackmamba-io/creator-skills) | Not reviewed. Review it under `sources/README.md` before porting anything from it | |
| Promotion of Boki's own reviewer | Skipped | |
