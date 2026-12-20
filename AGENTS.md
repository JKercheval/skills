# Agent instructions for this repo

This repo holds the user's personal agent skills and global instructions for Claude Code, Codex, and Antigravity.

- Each directory in `skills/` is one skill. `make sync` symlinks every skill into `~/.claude/skills/` (Claude Code) and `~/.agents/skills/` (Codex). Antigravity reads skills from Codex's folder.
- `global/` is the source for the instructions all three tools load in every session. `make sync` writes it into `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, and `~/.gemini/config/AGENTS.md` (Antigravity), and ends each file with a generated list of the invoke-only skills.
- `hooks/` holds a script Claude Code and Codex run at set moments: on each user message it adds the send time, and after compaction it adds `global/style.md` again. `make sync` installs it in `~/.claude/settings.json` and `~/.codex/hooks.json`, replacing only its own entries.

This file is for agents working on this repo. It is not one of the global files.

## Rules

- Pushing to `main` is fine in this repo only if you can push to `origin`. Otherwise, never commit to `main`: push a branch to your fork and propose a pull request to `origin`. To check, run `gh repo view "$(git remote get-url origin)" --json viewerPermission`, and never test by pushing. `WRITE`, `MAINTAIN` or `ADMIN` shows write access to the repository, but branch protection can still block a direct push to `main`, and `gh` may be signed in as a different account from the one git pushes with.
- This repo is public: keep private repo names, PR numbers and customer details out of files and commit messages.
- Create and edit skills in `skills/`, never in `~/.claude/skills/` or `~/.agents/skills/`. A skill created there is not in this repo, so other machines don't get it.
- Edit global instructions in `global/`, never in `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, or `~/.gemini/config/AGENTS.md`. `make sync` replaces those files, so an edit there survives only in a backup.
- Never edit `~/.claude/skills/synced/`. Claude Code downloads it from the user's claude.ai account and overwrites it.
- When you change a sentence in a file under `skills/`, search `skills/` for the old sentence. If another file has it word for word, make the same change there, or tell the user why that file keeps the old wording.
- When you add a writing rule in `global/`, or change one so that it rules out wording it allowed before, check every skill, including its reference files, and every file under `global/` against the rule in the same change, and fix each sentence that breaks it. Agents copy the wording of the files they load, so a skill that breaks a rule leads agents to break it.
- After adding, removing, renaming or editing a skill, or changing anything in `global/`, run `make validate`, fix every ERROR and resolve warnings or explain why they remain. Then run `make sync`.
- Run `make readme` before validation when adding, removing or renaming a skill or changing `metadata.short-description`, `metadata.example` or the invocation mode. The command generates the Skills table in `README.md` from frontmatter. Validation rejects a stale table. Update Workflows by hand if a sequence of skills or prompts changes.
- The README describes what's here and how to use it. Keep out meta commentary: why a section exists, what a skill replaced, where an idea came from, and when something was tested. That history goes in the `sources/` ledgers.
- If you change anything in `scripts/` or `hooks/`, run `make test`.

## Commands

| Command | Does |
|---|---|
| `make new NAME=x` | Create `skills/x/SKILL.md` from the template |
| `make validate` | Check every skill against the spec and the rules below, and check that the README's Skills table matches the skills |
| `make readme` | Rewrite the Skills table in `README.md` from each skill's frontmatter |
| `make sync` | Refresh skill links, generate the global files and install the hooks. Sync backs up changed regular global files and prints the diff. It skips symlinked global files and hook configurations. |
| `make status` | Show each skill's link state, plus skills in the tool folders that this repo does not manage |
| `make check-global` | Say whether each global file exists and whether this repo wrote it, and print how any changed file differs from what sync writes |
| `make adopt NAME=x` | Move a skill that was created directly in a tool folder into `skills/` and link it back |
| `make unlink` | Remove every link this repo created |

Per-machine settings go in `local.mk`: extra skill folders (`EXTRA_SOURCES`) and other repos' rules files to include in the global files (`GLOBAL_EXTRA`), for example a separate work repo. See `local.mk.example`.

## Writing a skill

### Hard limits

`make validate` enforces these. They come from the Agent Skills spec, which Claude Code and Codex both follow.

| Field | Limit |
|---|---|
| `name` | Required. 1 to 64 characters. Lowercase letters, digits, and single hyphens. No leading or trailing hyphen. Must equal the directory name. |
| `description` | Required. 1 to 1,024 characters. No XML tags. |
| `compatibility` | Optional. At most 500 characters. |

Claude Code's default limit for `description` plus `when_to_use` is 1,536 characters. The Claude API rejects names that contain "anthropic" or "claude".

### Choose a name and description that identify the task

[Codex CLI's skill guide](https://learn.chatgpt.com/docs/build-skills#skill-descriptions-in-codex-cli) describes a default listing of names and locations starting in 0.176.0. [Claude Code's skill guide](https://code.claude.com/docs/en/skills) describes a listing budget that can omit descriptions. Give automatic skills names that identify the task even when the agent receives no description.

- Say what the skill does and when to use it: "Reviews Python diffs for missing type hints and imports inside functions. Use when reviewing Python code or before the user commits Python changes."
- Write in third person. "Reviews diffs", not "I can review" or "You can use this to".
- Put trigger words early so the task stays clear if the tool shortens the description.
- Use the words the user would actually type: file types, tool names, task names.
- Keep skills from overlapping. If two descriptions match the same request, the agent picks unpredictably. Narrow one or merge them.
- Name skills by activity or subject. Avoid vague names like `helper` or `utils`.
- Give related skills a shared prefix so they group together when the user types `/` or `$`: `my-review-adversarial`, `my-review-code`. Every skill in this repo starts with `my-`, so typing `/my-` or `$my-` lists only these among the hundreds of commands and skills the tools ship. Don't reuse a name a tool already ships, such as Claude Code's `/code-review`.

### The two fields a person reads

The description helps the agent select a skill when the tool includes it. The repo uses two fields under `metadata` for readers.

| Key | Write | Shown in |
|---|---|---|
| `short-description` | One or two sentences on when to use the skill and what it gives back, under 200 characters. Don't address the reader as "you": in the global files "you" is the agent | The "Use it when" column of the README's Skills table, and for an invoke-only skill its line in the global files |
| `example` | What the user would type: `/name` with a realistic task, or a plain request for an automatic skill | The "Example" column of the README's Skills table |

`make validate` warns when a skill in this repo lacks either key, and when an invoke-only skill from another source folder lacks `short-description`.

### Automatic or invoke-only

Keep automatic skills few and give them distinct tasks. Test the nearest everyday requests as well as the requests that should load a skill. What the agent receives depends on the tool, its settings, the model and the installed skills.

A trigger must be distinct from everyday requests too, not only from other skills. "Why" also starts debugging questions ("why does this test fail?"), which is why `my-why` is invoke-only.

| Kind | Setting | Examples |
|---|---|---|
| Rules that apply to every task | Add a concise rule to `global/rules.md` or a writing rule to `global/style.md`. | "Show the exact command before a write to a shared system." |
| A task the agent should recognize from the request | Automatic (the default) | `my-how` ("how does X work"), `my-blast-radius` ("what could this break") |
| A fill-in template a chat app can run, with no code or shell access | Not a skill. A prompt in the user's Tiddly account. Chat apps and Switchboard's prompt picker can load a Tiddly prompt and cannot load a skill | `article-summary-takeaways`, `work-email-draft`, `tone-professional` |
| A workflow you run by name | Invoke-only: `make new NAME=x MANUAL=1` | `my-architect`, `my-review-code`, `my-implementation-plan`, `my-switchboard-orchestrator` |
| Library that other skills read | Invoke-only, with content in `references/` | `my-engineering-principles` |

Set both `disable-model-invocation: true` in `SKILL.md` for Claude Code and `policy.allow_implicit_invocation: false` in `agents/openai.yaml` for Codex. Use `make new NAME=my-example MANUAL=1` to generate both. `make validate` warns if the settings disagree.

The validator estimates the combined length of automatic names and descriptions against an 8,000-character fallback budget. This comparison cannot tell you which skills or descriptions the agent received.

### The body

- Keep `SKILL.md` under 500 lines and aim for [fewer than 5,000 tokens](https://agentskills.io/specification#progressive-disclosure). [Claude Code restores up to 5,000 tokens per skill after compaction](https://code.claude.com/docs/en/skills#skill-content-lifecycle). Put approval and recovery instructions early and tell the agent which procedures to reread before resuming.
- Include only what the agent does not already know. Cut explanations of common concepts.
- Don't restate sentence-level writing rules in a skill, such as which words to use or how long a sentence should be. They are in `global/style.md`, which every agent loads, and a second wording of a rule can conflict with the first. A skill says what its own kind of document needs, and says that the global rules apply. `my-unslop` is the exception: its list of faults to scan for is how it applies those rules. Where the list and `global/style.md` differ, follow `global/style.md`.
- Link each bundled file directly from `SKILL.md` by relative path and say when to read it. Put procedures in `references/`, scripts in `scripts/` and templates in `assets/`. Keep references one level deep. Validation warns about references and scripts without a direct link and rejects broken relative links. Paths in code examples don't count.
- Prefer a script over prose for anything that must be exact or repeatable.
- Avoid facts that change (dates, versions, "the new API"), unless the skill says when they were checked.
- An agent reads "always", "never", "first", and "every" as having no exceptions. Use them only for an instruction that has none. "Reproduce the bug first" stops an agent from reading the code before it reproduces the bug, even when reading the code is the faster way to find the cause.

### Work in both Claude Code and Codex

- Write tool-neutral instructions: "read the file", "run the tests", "spawn a subagent". Don't name a single tool's functions (`AskUserQuestion`, `Task`) unless the skill only makes sense in that tool. If so, say so in the description.
- To point at another skill's content, link the file by relative path: `[prove it works](../my-engineering-principles/references/prove-it-works.md)`. Don't rely on the agent invoking a skill by name, because Claude Code blocks invoking an invoke-only skill. Reading its files still works. Both tools tell the agent the skill's folder, and `make sync` links every skill into the same folder, so `../` links resolve. `make validate` reports any relative link whose target doesn't exist, so rename a file and fix its links in the same change.
- Use plain relative links, not `${CLAUDE_SKILL_DIR}`. Codex doesn't substitute it.
- Claude Code-only frontmatter (`disable-model-invocation`, `user-invocable`, `allowed-tools`, `context`, `model`, `paths`) is not in Codex's docs. Assume Codex ignores it.

### Test a new or revised skill

Test new skills after `make sync` in fresh sessions of both tools. For changes to a workflow, repeat the relevant [skill evaluation cases](tests/skill-evaluations.md) and compare with the previous behavior.

1. **It loads when it should.** From a directory where the request makes sense, send a request that doesn't name the skill: `claude -p "<request>" --output-format stream-json --verbose` and `codex exec "<request>"`. Confirm it loaded from the tool calls, not from what the agent says it did: a `Skill` call naming it in Claude Code's log, or a read of its `SKILL.md` in Codex's output. Invoke an invoke-only skill by name instead (`/name` or `$name`).
2. **It skips unrelated requests.** For an automatic skill, try a similar everyday request. For example, `my-unslop` should edit prose on request and leave the prose alone when asked for an opinion about the proposal it describes.
3. **It does what it says.** Check the output against the skill's steps. Use a throwaway project for skills that edit code.

## Global instructions

`make sync` writes the same text into `~/.claude/CLAUDE.md` (Claude Code), `~/.codex/AGENTS.md` (Codex), and `~/.gemini/config/AGENTS.md` (Antigravity): `global/rules.md`, then `global/style.md` if it exists. Each tool loads its file in every session. Sync writes Antigravity's file only if `~/.gemini/config/` exists, so a machine without Antigravity gets no file for it. Checked on 2026-12-04 with Antigravity CLI 1.5.24: an agent started through Switchboard had the whole file in its context.

The generated "Invoke-only skills" section tells the agent to read a named skill when the user asks for it. When the user asks which skills exist or fit a task, include the available automatic skills as well as this list. The section does not request unsolicited suggestions.

`manual_skills_section` in `scripts/skills.py` lists invoke-only skills in each tool's folder, including links installed from other repos. It uses `metadata.short-description` or the first sentence of `description` when the field is missing. Antigravity uses Codex's list.

- `rules.md` holds working rules for every task. `style.md` holds how to communicate. Both are plain Markdown with no frontmatter.
- Keep the combined text short. Claude Code's docs target under 200 lines per `CLAUDE.md` and say longer files reduce adherence. Codex reads at most 32 KiB by default. Antigravity reads at most 24,000 bytes of a rule file. `make validate` warns past any of these limits.
- The style is deliberately not a Claude Code output style. An output style needs a per-machine `outputStyle` setting and doesn't exist in Codex, so one text in both global files is simpler. If Claude Code ever follows the style noticeably worse than Codex, an output style is the thing to try.

## Keeping these rules current

Skill discovery and compaction were checked on 2026-12-16. The broader documentation check was on 2026-09-23. To repeat it, compare the linked guides above and the pages below with this file and the constants in `scripts/skills.py`. Update both and record what you checked.

- Agent Skills spec: https://agentskills.io/specification.md
- Claude Code skills: https://code.claude.com/docs/en/skills.md
- Anthropic authoring best practices: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices.md
- Codex skills: https://developers.openai.com/codex/skills.md
- Claude Code memory (CLAUDE.md): https://code.claude.com/docs/en/memory.md
- Codex AGENTS.md: https://developers.openai.com/codex/guides/agents-md.md

## Porting skills from other repos

Read `sources/README.md` before reviewing or porting skills from an upstream repo. It has the review procedure, the porting rules, and the user's selection criteria. Each upstream repo has a ledger in `sources/` that records the last commit reviewed.
