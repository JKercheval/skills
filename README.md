# skills

My agent skills and global instructions for Claude Code, Codex, and Antigravity, kept in one place and synced to every machine with `make sync`.

## Quickstart on a new machine

Requires `make`, [uv](https://docs.astral.sh/uv/), and `python3`. Details are in [Set up a machine](#set-up-a-machine).

```bash
git clone https://github.com/shane-kercheval/skills.git ~/repos/skills   # any folder name works
cd ~/repos/skills
make check-global   # shows how any existing CLAUDE.md or AGENTS.md differs from what sync writes
make sync           # links the skills, writes the global files, installs the hooks
```

- If `make check-global` shows edits to a regular file, move any rules worth keeping into `global/rules.md` before syncing. Sync backs up the file and replaces it.
- If a global file or hook configuration is a symlink, sync reports both paths and skips it. Decide where to keep the contents before replacing the link. If a skill name conflicts with an existing directory or unmanaged link, reconcile the two copies and rerun sync. A collision stops global file and hook generation.
- In Codex, open `/hooks` once and approve the two hooks.

## What `make sync` sets up

| What | Source in this repo | Claude Code reads | Codex reads | Antigravity reads |
|---|---|---|---|---|
| Skills | `skills/<name>/` | `~/.claude/skills/<name>` (symlink) | `~/.agents/skills/<name>` (symlink) | `~/.agents/skills/<name>`, the folder Codex reads |
| Working rules, then any other repo's rules named in `local.mk`, then writing and communication style | `global/rules.md`, then each `GLOBAL_EXTRA` file, then `global/style.md` | `~/.claude/CLAUDE.md` (copy) | `~/.codex/AGENTS.md` (copy) | `~/.gemini/config/AGENTS.md` (copy) |
| The list of manual skills | `metadata.short-description` in each installed skill's `SKILL.md` | The end of `~/.claude/CLAUDE.md` | The end of `~/.codex/AGENTS.md` | The end of `~/.gemini/config/AGENTS.md`, with the same list as Codex |
| Hooks | `hooks/session_context.py` | `hooks` in `~/.claude/settings.json` | `~/.codex/hooks.json` | Nothing: sync installs no hooks for Antigravity |

All three tools get the same rules and style and load them in every session. There's nothing to select or switch. `make sync` writes Antigravity's file only if `~/.gemini/config/` exists. Antigravity keeps its global settings in that folder, so a machine without Antigravity gets no file for it.

In Claude Code and Codex, the hooks add two things the global text can't:

- **The time on every message.** Neither tool tells the agent when a message was sent, so it can't tell that hours or days passed. The hook adds a line like "User message sent Mon 2026-09-28 21:40 PDT" to each of your messages, and the style tells the agent to re-introduce earlier context after a long gap.
- **The style again after compaction.** When a long session is summarized to free space, the hook adds `global/style.md` back in with a note to follow it. For drift before that, invoke `my-unslop` with no text: it rereads the writing rules and rewrites its last reply.

## Skills

The agent can choose an **automatic** skill for a matching request. You can also invoke it by name. Start a **manual** workflow by name with `/name` in Claude Code or `$name` in Codex.

Each global file lists manual skills with their descriptions from the table. Ask "what skills do I have?" or "which skills fit this?" for both manual and available automatic skills. An active skill can read another skill's linked files. For example, `my-teach` uses `my-why` to check the reasons behind a design. The Switchboard orchestrator can also suggest a manual skill for a new task.

The table is generated. To change a row, edit `metadata.short-description` or `metadata.example` in the skill's `SKILL.md` and run `make readme`.

<!-- skills-table:start. `make readme` writes this table from each skill's metadata. Edit the skill, not the table. -->
| Skill | Mode | Use it when | Example |
|---|---|---|---|
| `my-blast-radius` | Automatic | A change looks small but isn't trusted. Finds what it could break outside its own diff, and proves the facts its safety depends on by running code. | "What could commit 04168bc break?" |
| `my-how` | Automatic | Understanding how code works before changing it, or deciding where new code should live. | "How does `make sync` decide whether to overwrite `CLAUDE.md`?" |
| `my-pr-description` | Automatic | Writing a PR title and description: why the change exists, what it does, and how it was tested. | "Write a PR description for this branch." |
| `my-tdd` | Automatic | Fixing a bug that has a cheap test path, or any change where a failing test should come first. | "Bug: `slugify('Hello, World!')` returns `hello,-world!`. Fix it." |
| `my-technical-writing` | Automatic | Writing for readers who did not see the conversation, including documentation, plans, design docs, tickets, reviews and commit messages. | "Write a README section on how to run the tests." |
| `my-unslop` | Automatic | Cleaning up or reviewing existing text against the writing rules, or redoing the agent's last reply when it broke them. | "Clean up this paragraph: ..." |
| `my-alignment-doc` | Manual | Agreeing on the problem and the solution before a plan's milestones are written. Writes a short, exact proposal as the opening of the plan's file, or as its own file. | `/my-alignment-doc plans/2026-11-03-archive-build-logs.md` |
| `my-architect` | Manual | The design of new code is still open: a module, API, or data model with several workable shapes. Proposes two or three designs as real types and signatures, recommends one, and stops. | `/my-architect a cache for the pricing API` |
| `my-create-git-worktree` | Manual | Starting a branch in its own folder next to the repo, from the remote's latest base. | `/my-create-git-worktree ui-updates` |
| `my-design-doc` | Manual | Agreeing on how a large or complex project will be built, after the alignment doc and before the plan: its parts, what each is responsible for, the contracts between them, and the stored data. | `/my-design-doc plans/2026-11-03-archive-build-logs-design.md` |
| `my-engineering-principles` | Manual | Loading the index of engineering principles. Other skills link to individual principles, so this is rarely needed. | `/my-engineering-principles` |
| `my-figure-it-out` | Manual | A task too big to just do and too small for a written plan, such as a migration across many call sites. Works in small verified units and reports with evidence. | `/my-figure-it-out move every caller to AsyncStore` |
| `my-implementation-plan` | Manual | Writing a milestone-by-milestone plan for a coding agent that was not in the conversation, after the approach is agreed. | `/my-implementation-plan plans/2026-11-03-done-column.md` |
| `my-implementation-plan-execute` | Manual | Building a plan one milestone at a time, with open questions raised first and a stop for review after each milestone. | `/my-implementation-plan-execute plans/2026-11-03-done-column.md` |
| `my-implementation-plan-review` | Manual | Reviewing an implementation plan against the code before anything is built. Read-only. | `/my-implementation-plan-review plans/2026-11-03-done-column.md` |
| `my-project-plan` | Manual | Writing a plan for a multi-step project that is not all code: tools, documents, people. | `/my-project-plan plans/evals.md` |
| `my-project-plan-review` | Manual | Reviewing a project plan before work starts: its goal, milestone order, evidence of done, and the tool assumptions it relies on. Read-only. | `/my-project-plan-review plans/evals.md` |
| `my-reflect` | Manual | A session went wrong or taught something worth keeping. Proposes edits to a skill, the global rules, or the project's `AGENTS.md`, and applies the approved ones. | `/my-reflect` |
| `my-review-adversarial` | Manual | Reviewing a PR or a large or risky change. Three reviewers each look for a different kind of problem, and the findings are filtered before they are reported. | `/my-review-adversarial review PR 123` |
| `my-review-ai-feedback` | Manual | Deciding what to do about reviews written by AI agents. Checks each finding against the code or plan, and says whose decision each one is. | `/my-review-ai-feedback reviews.md` |
| `my-review-code` | Manual | Reviewing a code change for design flaws, code smells and bugs. Distinguishes confirmed findings from suspected ones. | `/my-review-code` |
| `my-review-cross-check` | Manual | Checking another reviewer's findings on a change this agent also reviewed. Confirms or refutes each one against the code. | `/my-review-cross-check` |
| `my-review-followup` | Manual | Handing a plan or change to another agent for a follow-up review. Drafts the brief: what to read, what is decided, what changed, and where to focus. | `/my-review-followup` |
| `my-review-pre-pr` | Manual | Reviewing a whole branch before a pull request for integration problems, compatibility breaks, leftovers and missing plan commitments. | `/my-review-pre-pr plans/2026-11-03-done-column.md` |
| `my-switchboard-orchestrator` | Manual | Directing Switchboard's coding agents from one session: briefs, review rounds, and reports, without writing code. Takes `plan`, `analysis`, or `data science` after its name. | `/my-switchboard-orchestrator plan` |
| `my-teach` | Manual | Understanding a change, subsystem, or concept, not just getting a summary of it. Builds the explanation and its diagrams up one piece at a time. | `/my-teach the retry worker` |
| `my-why` | Manual | Finding the reason code is the way it is, from git history, PRs, tickets, and docs. Not for debugging a failure. | `/my-why is the retry limit 3 in the upload client?` |
<!-- skills-table:end -->

## Workflows

Two ways of working use the same skills: you directing one agent in Claude Code or Codex, and the `my-switchboard-orchestrator` skill directing several agents through Switchboard. The table maps each step to what runs it. Every piece is a skill in this repo, except Switchboard's two builtin prompts (`code-review` and `analyze-ai-reviews`), which live in the Switchboard repo as copies of `my-review-code` and `my-review-ai-feedback`.

| Step | You, with one agent | The orchestrator, with Switchboard agents |
|---|---|---|
| Agree the approach | Discuss it. `/my-architect` when the shape is still open | Plan mode: agents investigate. The orchestrator settles what the evidence settles and brings you every choice of scope, direction, or tradeoff |
| Agree what will be built | `/my-alignment-doc`. It writes a short proposal as the opening of the plan's file and stops for your agreement | A writer agent gets `/my-alignment-doc`. The orchestrator brings you the document with its open questions, and no plan is written until you agree |
| Agree how it will be built | Use `/my-design-doc` for shared contracts, stored data that several parts must agree on or decisions that would be hard to reverse. Review the file before proceeding. | An agent drafts the design. Reviewers check it against the code before you review the file and its open questions. |
| Write the plan | `/my-implementation-plan` adds milestones below the agreed proposal and links to any design doc. Use `/my-project-plan` for projects beyond one codebase. | The writer gets the matching skill, agreed documents, decisions and reasons. |
| Read the plan | You read it before any agent reviews it. | The orchestrator reads it on your behalf and runs the review. |
| Review the plan | Run `/my-implementation-plan-review` or `/my-project-plan-review`, ideally in the other tool, then `/my-review-ai-feedback`. | Reviewers check the plan against the agreed documents. You approve the summary and decide the questions the orchestrator brings to you. |
| Build | `/my-implementation-plan-execute`, which stops after each milestone. `/my-figure-it-out` for a task with no plan | Execute mode: the implementer builds one milestone and leaves it uncommitted |
| Review the change | `/my-review-code`. `/my-review-adversarial` for a large or risky change. "What could this break?" for impact outside the diff | Switchboard's review workflows, with its builtin `code-review` and `analyze-ai-reviews` prompts. `/my-review-ai-feedback` when a round runs without a workflow |
| Decide what to act on | `/my-review-ai-feedback` | The orchestrator settles technical findings and brings you the rest |
| Re-review after fixes | `/my-review-followup` drafts the brief for the next reviewer | Another round with the same reviewers, with what is already decided in the brief |
| Before the PR | `/my-review-pre-pr` | The implementer drafts with `my-pr-description`, and a reviewer checks the description against the diff. A new reviewer gets `/my-review-pre-pr` when the whole PR needs another review |
| Open the PR | You | The orchestrator proposes it and opens it on your yes |

**Building something where the design isn't settled.**

1. Discuss the problem with the agent.
2. Run `/my-architect` if the shape is still open. It proposes two or three designs as real types and signatures, recommends one, and stops.
3. Review and adjust the sketch in conversation until you agree.
4. Run `/my-alignment-doc`. It writes a short proposal that says what the problem is, what the solution is, and what the solution does in the hard cases, and it stops for your agreement.
5. Run `/my-design-doc` if components share a contract or stored data, or a design choice would be hard to reverse. It describes the components and their responsibilities, then stops for your agreement.
6. Write the plan with `/my-implementation-plan`. It adds the milestones below the agreed alignment doc. The agreed sketch is part of the discussion, so the plan builds on it. Its first milestone is usually filling in the stubs.
7. Review it with `/my-implementation-plan-review`, ideally in the other tool, and decide what to change with `/my-review-ai-feedback`. Then build it with `/my-implementation-plan-execute`, which stops after each milestone for your review.

If the approach is already clear from the discussion, skip step 2.

**A medium task without a plan.** `/my-figure-it-out`. It stops to show you its framing first only if the run will take hours.

**Fixing a bug.** Describe the failure. When there is a practical test, `my-tdd` reproduces the bug, fixes it and shows the test passing. For a change to shared code, ask "What could this break?" or name `my-blast-radius` to check the impact before merging.

**Reviewing a change.** `/my-review-adversarial` for a large or risky change, where three reviewers each look for a different kind of problem. Ask "what could this break?" for the narrower question of impact outside the diff. For a one-pass review, the last pass before a PR, or deciding what to act on from the reviews, use `/my-review-code`, `/my-review-pre-pr`, and then `/my-review-ai-feedback`.

**Reviewing someone else's pull request.** With one agent, `/my-review-code` with the PR's diff named. Through Switchboard, `/my-switchboard-orchestrator` with the PR's link: two reviewers run `/my-review-code` in parallel, each checks the other's findings with `/my-review-cross-check`, and the orchestrator settles them, explains the PR and its verdict to you in plain terms, and posts the review after you approve it.

**Working in unfamiliar code.** Ask how it works first. `my-how` answers a narrow question directly, and spreads a question about a whole subsystem across parallel explorers. Before changing something whose shape looks odd, run `/my-why` on it: it ends with what the history says to preserve, change, and avoid.

**Writing.** The global writing rules cover replies and documents. Use `my-pr-description` for a pull request, `my-technical-writing` for documentation, plans and commit messages, and `my-unslop` to review or revise existing text. Invoke `my-unslop` with no arguments to rewrite the last reply. Use `/my-teach` for an explanation of a change or subsystem.

**Checking a change in the running app, not just the tests.** In Claude Code, `/verify` after the change. For a project with a multi-step setup, run `/run-skill-generator` in it once first. See [Built into Claude Code](#built-into-claude-code).

## Built into Claude Code

Claude Code ships these skills itself. They aren't in this repo, and Codex has no equivalent.

| Skill | Does | Example |
|---|---|---|
| `/verify` | Builds and starts your project, then checks that a code change does what it should in the running app, without falling back to tests or type checks. If it had to work out how to start the app, it saves the steps to `.claude/skills/verify/SKILL.md` in the project | After fixing Tiddly's search box: `/verify search returns notes that match body text` |
| `/run` | Starts your project and drives it so you can see a change working | `/run and open the notes list` |
| `/run-skill-generator` | Works out how to start the project from a clean environment (installs, env vars, database, launch commands) and saves the steps as a skill at `.claude/skills/run-<name>/`. `/run`, `/verify`, and other agents in the project then follow those steps instead of guessing them from the README | Once per project, and again when the setup changes |

`/run` and `/verify` work without setup on simple projects, but guess wrong when starting the app takes several steps. Run `/run-skill-generator` once in those projects. Claude edits the saved steps itself when one fails. The generated skill is committed to that project, not this repo.

To let Codex use the saved steps too, link them into the folder Codex reads project skills from, and commit the link:

```bash
mkdir -p .agents/skills && ln -s ../../.claude/skills/run-<name> .agents/skills/run-<name>
```

## Skill or Tiddly prompt

- **A skill,** when a coding agent (Claude Code or Codex) will run it, or it needs extra files, scripts, or links to other skills. Codex can't use Tiddly's prompts at all.
- **A Tiddly prompt,** when it's a fill-in template used in chat apps (the Chat tab, claude.ai, ChatGPT), where skills aren't available.
- **Both,** rarely. Keep the skill as the real version and update the prompt copy when it changes.

## Set up a machine

Requires `make` and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/shane-kercheval/skills.git ~/repos/skills
cd ~/repos/skills
make sync
```

The folder can have any name and location, for example `~/repos/skills-personal` where `skills` is taken. `make sync` links to wherever the repo is.

Run `make check-global` before the first sync to inspect differences in existing global files. Sync backs up regular files it didn't generate and leaves existing symlinks at those paths untouched.

Codex runs a new or changed hook only after you approve it. After the first `make sync`, and after any change to the hook commands, run `codex` and open `/hooks` to approve them. Claude Code runs them right away.

On a work machine, copy `local.mk.example` to `local.mk` and set two things there. `EXTRA_SOURCES` adds another repo's skill folders. `GLOBAL_EXTRA` names another repo's rules file, such as `~/repos/work-skills/global/rules.md`, and `make sync` puts its text into every global file after `global/rules.md`. That repo's own sync must not write to the global files, because this sync replaces them whole.

When the orchestrator posts a pull request review for you, it signs the review with the name of the GitHub account `gh` is signed in to. To sign with a different name, set `REVIEWER_NAME` in your shell profile, for example `export REVIEWER_NAME=Shane` in `~/.zshrc`.

## Day to day

| Task | Command |
|---|---|
| Update this computer with changes pushed from another one (runs `git pull`, then `make sync`) | `make pull` |
| Create a skill | `make new NAME=my-skill` (add `MANUAL=1` for invoke-only), fill in `SKILL.md`, then `make readme validate sync` |
| Change a skill's row, name or invocation mode | Edit the source under `skills/`, then run `make readme validate sync`. |
| Move a skill created in `~/.claude/skills` into the repo | `make adopt NAME=my-skill` |
| Change a skill's instructions or the global rules or style | Edit the source in `skills/` or `global/`, then run `make validate sync`. |
| Change another repo's rules that `GLOBAL_EXTRA` includes, such as the work rules | Edit that repo's rules file, then `make sync` here |
| Check what's linked and generated | `make status` |
| See how existing global files differ from what sync writes | `make check-global` |
| List all commands | `make` |

Follow the [contribution rules](AGENTS.md#rules) after every edit. Skill links expose changes on disk immediately, but the generated tables and global files contain copies. Run `make readme` for changes to the skill list or table fields, and update the workflow examples separately. Run `make test` for scripts or hooks. Validate and sync every skill or global change.

## Why skills are symlinks but global files are copies

Symlinks are simpler, and skills work fine as symlinks in both tools. The global files can't be:

- Claude Code skips a symlinked `~/.claude/CLAUDE.md` in Cowork sessions. Its memory docs say so.
- Codex has no way to import one file into another, so its only global file, `~/.codex/AGENTS.md`, has to hold the rules and the style together. `make sync` assembles it, and writes the same text to `~/.claude/CLAUDE.md` and to Antigravity's `~/.gemini/config/AGENTS.md`.

Each generated file starts with a comment naming its source and a hash of its contents. If a regular file differs from the last generated copy, sync makes a timestamped backup, replaces the file and prints the diff. At a terminal you can choose whether to keep the backup. Without a terminal, sync keeps it and asks the agent to report the backup and diff.

## Why the style isn't a Claude Code output style

Claude Code has output styles, a slot for "every response in a certain voice, length, or format". We don't use one:

- A style applies only once `outputStyle` in each machine's `~/.claude/settings.json` names it. A machine without that setting silently has no style.
- Codex has no output styles, so the style text has to go into `~/.codex/AGENTS.md` anyway. Putting the same text into `~/.claude/CLAUDE.md` gives one mechanism for both tools.
- `CLAUDE.md` also reaches Claude Code's general-purpose subagents. Output styles don't.

An output style sits in Claude Code's system prompt, while `CLAUDE.md` arrives as context. We have no evidence that this changes how well Claude follows it. If Claude ever follows the style noticeably worse than Codex, an output style is the thing to try.

`claude -p` loads `~/.claude/CLAUDE.md` like an interactive session. `claude --bare -p` skips everything in `~/.claude`, so it gets neither the rules nor the style.

## Other files

- `AGENTS.md` has the authoring rules and repo rules for agents working on this repo. `CLAUDE.md` imports it for Claude Code. Neither is a global file.
- `sources/` tracks upstream skill repos, the last commit reviewed, and what was ported.

## Ideas

- **Skill suggester.** Mine recent sessions for corrections I repeat, and propose capturing each as a skill or rule. `my-reflect`'s transcript script would need to cover a window of days across projects. A lighter option: one line in `global/rules.md`, "When I give the same instruction or correction for the second time, suggest capturing it in a skill."
