---
name: my-alignment-doc
description: Writes an alignment doc, the short proposal that is agreed before an implementation plan is written. It says what problem is being solved and why, what the solution is, and what the solution does in the hard cases, at the level of the product or system and not of the code. Written as the opening part of the plan's file, or as its own file for a project with more than one plan. Use when the user invokes /my-alignment-doc or $my-alignment-doc, before my-implementation-plan writes the milestones.
metadata:
  short-description: "Agreeing on the problem and the solution before a plan's milestones are written. Writes a short, exact proposal as the opening of the plan's file, or as its own file."
  example: "/my-alignment-doc plans/2026-11-03-archive-build-logs.md"
disable-model-invocation: true
---

# Alignment doc

Write an alignment doc, based on our discussion or on the brief you were given.

An alignment doc is the proposal that is agreed before anyone writes an implementation plan. It says what we are solving and why, what the solution is, and what the solution means precisely. It leaves how to build the solution to the plan.

The document has two types of readers. The first is the person or group of people who has to agree to it, called the approver below. Write for a colleague who knows the product or system and was not in the discussion, even when the approver was. After the opening, the approver can say what would change and why that helps. After one reading, they can answer "yes, write the plan" or "change this first", and they can predict what would happen in a hard case the document does not mention. The second type of reader is the agent that writes the implementation plan. It treats each statement in the document as a requirement, and each detail the document leaves out as its own to choose.

Write the alignment doc as the opening part of the implementation plan's file, and write only that part: the [my-implementation-plan](../my-implementation-plan/SKILL.md) skill adds the milestones below it after the approver agrees. Write it as its own file, which each plan links to, when you were asked for a standalone document or when the project will have more than one implementation plan. If the user gave a path after the skill name, write there. Otherwise use the repo's existing location for plans if it has one, and otherwise ask where to save it. Treat anything else the user typed after the skill name as context for the document.

Three finished examples are in [references/examples.md](references/examples.md). Read them before you write, for the level of detail and the tone. Their shapes differ on purpose, so copy the headings and the order of none of them.

Write it by the rules in the [my-technical-writing](../my-technical-writing/SKILL.md) skill: load that skill by name before writing. If you don't have that skill, write for a reader who starts cold: define each term where it first appears, and say what a thing does for a person before what the code does.

## What every alignment doc does

These hold for every alignment doc.

- **It starts with a very short statement of what the document proposes and why, usually one or two sentences, written in bold and followed by a horizontal line (`---`).** Say what kind of change it is and name what it changes: "a feature in the support inbox", not "a feature", and "a change to the Elasticsearch cluster that holds build logs", not "a change to our system". Say what the change is expected to achieve, with the figure when there is one. Name the approach when the same result could be reached in a way the approver would judge differently, such as buying a service that the team could build. When the benefit comes at a cost that could change the approver's answer, such as a feature that customers lose, name that cost too. A reader who reads only these lines can say what the project is and why it is worth doing. The title names the change.
- **Below the line, it opens with the problem, the proposed change, and why the change solves the problem.** When the change has several parts, name each part in a short list instead of adding sentences to the paragraph, and leave the detail of each part to the body. State the problem as what goes wrong now, not as the absence of the change: "agents archive conversations by mistake", not "the inbox has no undo". Write no goals section, because it would repeat the opening.
- **It passes the two-teams test.** Could two teams follow the document exactly and build different results, one of which the approver would reject? If so, add the sentence that prevents it. If the approver would accept either result, leave the choice to the plan. High level means few statements, each one exact. State each behavior so that someone could build something that contradicts it: "handles conflicts gracefully" cannot be contradicted, and "the later save would win, and the earlier editor would see a notice that holds their unsaved text" can.
- **It settles the situations where a reader could expect a different outcome.** Look for them before you draft. Walk through the main flow one step at a time and change one fact at each step, such as moving an action past a deadline or starting with work that is already in progress. For a technical change, also look at what happens on a failure and while the change is partly released. Explore more situations than you include. Include a situation only when a reader could expect an outcome other than the one proposed, and say what would happen in it.
- **It describes the change from outside the thing being changed.** For a product change, that is what its users see and can do. For a technical change, it is what callers, operators, and the engineers who work in the code get, such as speed, cost, limits, and behavior on failure. Name an internal part, such as a file, a table, or a library, only when the reader needs it to understand why the approach works or what it costs, or when choosing it is what the approver agrees to.
- **It says what happens now and what would change.** Where the proposal changes or removes an existing behavior, say what that behavior is now: "a failed call would be retried three times with a growing pause, where it is now retried without a pause until it succeeds". Write what the system does now in the present tense and the proposal with "would". Check each claim about the current system against the code, the product, or the data, and say where each figure comes from. When a figure is not known, say so. Mark an estimate as an estimate, and say what it rests on.
- **It puts anything the approver would be surprised to learn later that they had agreed to where a reader who skims finds it.** Start a paragraph or a bullet with it, and don't leave it in the middle of a paragraph. Examples are a new element on a screen users see, a response that would become slower, and a new table that would grow very large. A detail that only makes a behavior exact, such as which key triggers an action, can stay inside its paragraph.
- **It is one complete proposal, and its open questions are at the end.** Sort what the discussion or the brief holds into what the approver decided, what was only suggested, and what was not discussed. An open question is a choice that the approver has not made and might make differently from your recommendation. Use the recommended answer throughout the document, and list the question at the end. A choice the approver would accept either way is not an open question, so leave it to the plan. For each open question, give the question, the recommended answer and its reason, the strongest reason for a different answer, and what that answer would change in the document. Leave out a question that the code or the discussion answers.
- **It is not addressed to anyone.** Write no "you" and no request to the reader. "We propose" is fine.

If you cannot recommend an approach without an answer you don't have, ask whoever asked for the document before you draft.

## What to consider

Each item below applies only in the situation it names. None of them is a part the document must have. Choose the headings and the order to fit the project. A short document needs no headings.

- When the problem or the change is hard to picture from a description, add a concrete example, such as a number before and after, or one situation followed from start to end when the behavior is a sequence of steps. The example illustrates the document's statements and does not replace them.
- When a situation is the reason a part of the solution exists, say so where you describe that part.
- When you show a sample of the result, such as screen text, an error code, or a sketch of a layout, say which parts are commitments and which are illustration. Otherwise the approver argues about draft wording, or the agent that writes the plan treats a sketch as a requirement.
- When something would be hard to undo after release, such as a data migration, a change to a public API, or a message sent to customers, say what it is and what going back would take.
- When the approach makes something worse, or leaves part of the problem unsolved, say what and for whom.
- When a reader would ask "why not just do X?", answer in two or three sentences.
- When a reader would assume the work includes something that it does not, say so, and say what happens in that situation instead.
- When the project exists to move a number, such as a cost, a response time, or an error rate, give the baseline and how it was taken, what causes it, the mechanism that would change it, the target, and what gets worse in exchange. Say what result would meet the number and still not count.
- When the project changes how the system is built and not what it does, such as a refactor or a move to another library, say what would stay the same for callers, what would change for the engineers who work in the code, and how the system would run while the change is partly done.

## Check the draft

Read the draft as someone who has only the document.

- Apply the two-teams test to each part. Where the document fails it, add the missing sentence or list the choice as an open question. Cut a detail the approver would accept either way.
- Pick a hard situation the document leaves out, and point to the words that determine its outcome. If you need a fact from the discussion to decide it, put that fact in the document.
- Check the first lines and the opening against the hardest situation, and change them if they claim more than that situation allows. "Reminders would stop as soon as the customer pays" claims too much for a product that never receives a bank transfer. "Reminders would stop when the payment is recorded" does not.
- Ask whether a reader could say what approving the proposal would change in practice, compared with what happens now. If they could not say it for a part of the proposal, add what happens now to that part.
- Ask who would be worse off after the change, and what part of the problem would remain. If the document does not say, add it.
- For each open question, read the document as if a different answer had been chosen, and confirm that the question names everything that would change.

Length follows the number of statements the approver has to agree to, not the size of the project. A small change takes a few paragraphs. Leave out the history of the discussion. Don't shorten a document by making a behavior less exact.

## Stop before the plan

- Stop after the document. Write no milestone and no other part of the plan before the approver agrees.
- Reply to whoever asked for the document with the file's path. In the reply, point to the document's open questions and to the tradeoff in it that is most likely to change the approver's answer, and report anything you found that contradicts the brief. Keep that report out of the document. Don't summarize the proposal in the reply, because the approver agrees to the text in the file.
- When the approver answers an open question or asks for a change, edit the document in place. Move each answer into the body, remove it from the open questions, and update each statement and example the answer affects. Add no change log.
- After the approver agrees, the plan continues below the agreed text or links to it. The plan does not summarize the document or copy its sections, because a second version can drop the exception the approver cared about. If planning or building shows that an agreed outcome has to change, bring the change to the approver and update the document.
