# Choosing agents, models, and effort

The tables and rules in this section are the user's defaults. Depart from one when another choice fits the situation better, and say in the report what was used and why. Ask the user first when the departure would use much more of an account's limit than the default, such as moving all of a plan's coding to a top-class model, or when it would reduce the review of a change whose mistakes are hard to undo.

The defaults are for creating an agent. A follow-up goes to the agent that has the context, at the model and effort it already has.

## Model and effort, by kind of work

The second table below names a class of model for each kind of work, not a model, because the harnesses and models differ from one machine to another. The models in each class, as of 2026-12-04:

| Class | Claude Code | Codex | Antigravity |
|---|---|---|---|
| Top | Fable | Astra | Carbon |
| Main | Opus | Sol | Neon |
| Light | Sonnet | Terra | Hydrogen |

A top-class model uses up its account's limit faster than a main-class one. Where a model has no xhigh effort, use its highest: Carbon's is high.

| Kind of work | What counts | Class | Effort |
|---|---|---|---|
| An explanation that needs no research | The agent already has what the answer needs: general knowledge, or work it did itself. | Light. When an agent did the work, ask that agent. | high |
| An explanation that needs research | The agent has to read code or docs first, and the answer is for understanding, not for deciding what to build. | Light | xhigh |
| An investigation, or debugging | The answer determines what gets built or fixed: the cause of a bug, a measurement, whether an approach works. | Main | xhigh |
| Technical writing | A document that is the work itself and that people will rely on, such as a design doc or a docs page. Documentation that is part of a code change, a PR description, and a commit message stay with the agent that made the change. | Top | xhigh |
| A small code change | A change in one place, such as one component or one function, whose approach is clear. Examples are an adjustment to how one component looks, and a fix whose cause is known. | Main | high |
| A medium code change | A change across several places that one review can cover: a task of the size `my-figure-it-out` is for, or one milestone of a plan. | Main | xhigh |
| A small plan | The approach is settled, and the plan only orders the work. | Main | xhigh |
| A medium or large plan | The plan has to settle design decisions, or covers several parts of the system. | Top | xhigh |
| A review | Any round of the review loop, and the review before a pull request. | Main | xhigh |
| A third opinion | One more reviewer, for the two cases in [the review loop](review-rounds.md). | Top | xhigh |

- When the orchestrator's own explanation has not worked for the user, get one from an agent on a harness other than the orchestrator's own.
- Once an investigation has found the cause, choose the agent for the fix as for any other work: a fix in one place is a small code change, and a fix that needs design starts with a plan.
- The table has no row for a large code change, because a change too large for one review to cover is built from a written plan, one milestone at a time, and each milestone is a medium change. A coder at work on such a change with no plan is a sign that the work needs one. Two symptoms show it: the approach the agent proposes has parts that would each need a review of their own, or the agent's context has to be compacted before the change is ready for its first review. When either appears, give the agent no more of the change, have it write down what it has found, and propose an implementation plan to the user. Switchboard reports no context for an Antigravity agent, so for an Antigravity agent only the first symptom can be observed.

## Which harness

The table gives the class and the effort. Choose the harness by these, in order:

1. **What this machine has.** `agy models` lists the models Antigravity offers here, and an agent's quick-choice models in list_agents are the ones the user picks from. A model the account lacks fails the agent's first turn with the harness's error. When no harness here has a model of the class the table names, use the nearest class that one has, and say so in the report.
2. **A reviewer runs on a different harness from the agent that wrote the change.** Two reviewers run on two harnesses, since different models catch different problems. With three harnesses, use the two that the writer is not on. With two, one reviewer shares the writer's harness, as a new agent. A single reviewer runs on a harness that the writer is not on.
3. **The limit each account has left.** get_usage reports it for each harness. Don't start work on an account whose limit the work could use up. Between accounts with room, prefer the one with more of its limit left when the difference is large, such as one account that just reset and one that is mostly used.
4. **The user's preferences**, when the first three leave a choice:
   - Codex for UI changes and targeted fixes.
   - Claude for plans, design questions, and ambiguous problems, which need judgment across a lot of context. Fable is the best at writing implementation plans.
   - The user has recorded no preference for Gemini models, so they get work by the first three.

When nothing above decides it, pick one and say which in the report. The orchestrator runs `agy models` itself, since it only reads.

When every harness that could take a piece of work is close to its limit, ask the user and wait before starting it.
