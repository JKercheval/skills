---
name: my-design-doc
description: Writes a design doc, the short technical proposal that is agreed after the alignment doc and before an implementation plan. It says how the solution will be built, at the level of its parts, covering what each part is responsible for, the contracts between the parts, the stored data, and how the system moves from its current state to the new one. For a project whose parts have to agree with each other, or whose design would be hard to undo. Use when the user invokes /my-design-doc or $my-design-doc.
metadata:
  short-description: "Agreeing on how a large or complex project will be built, after the alignment doc and before the plan: its parts, what each is responsible for, the contracts between them, and the stored data."
  example: "/my-design-doc plans/2026-11-03-archive-build-logs-design.md"
disable-model-invocation: true
---

# Design doc

Write a design doc, based on our discussion or on the brief you were given.

A design doc is the technical proposal that is agreed after the alignment doc and before anyone writes an implementation plan. The alignment doc says what will be built and why. The design doc says how it will be built, at the level of its parts: what each part is responsible for, the contracts between the parts, the data that is stored, and how the system moves from its current state to the new one. It leaves what happens inside one part, and the order in which the work is done, to the plan.

A part is a piece of the system that can be built or changed on its own and that the rest of the system reaches only through a contract, such as a service, a module, a job, a table, or an outside system. A contract is what one part guarantees to another: the operation or the message, when it happens, what it carries that the other part reads, and what the other part can rely on, such as order, repetition, and timing.

The document has two types of readers. The first is the engineer or group of engineers who has to agree to it, called the approver below. Write for a colleague who knows the system and was not in the discussion, even when the approver was. After the opening, the approver can say how the solution would be built and why it would be built that way. After one reading, they can answer "yes, write the plan" or "change this first", and they can say which part would handle a case the document does not mention. The second type of reader is the agent that writes an implementation plan from the document. It treats each statement in the document as a requirement, and each detail the document leaves out as its own to choose.

Read the alignment doc before you write, and link to it in the document's first lines. The design builds what the alignment doc says. Don't summarize the alignment doc or copy its sections into the design doc, because a second version can leave out an exception that its approver cared about. Mention a behavior from it where the design says which part delivers that behavior. If the alignment doc still lists open questions, design for its recommended answers and say so in the reply. If the design shows that a statement in the alignment doc has to change, or meets a choice that the alignment doc does not settle and that its approver might make differently, list that as an open question in the design doc and report it in the reply. Ask first only if you cannot recommend a design without the answer. When there is no alignment doc, start the document with two or three sentences that say what is being built and why.

Write the design doc as its own file, which each implementation plan links to. If the user gave a path after the skill name, write there. Otherwise use the repo's existing location for design docs or plans if it has one, and otherwise ask where to save it. Treat anything else the user typed after the skill name as context for the document.

Two finished examples are in [references/examples.md](references/examples.md). Read them before you write, for the level of detail and the tone. Their shapes differ on purpose, so copy the headings and the order of neither.

Write it by the rules in the [my-technical-writing](../my-technical-writing/SKILL.md) skill: load that skill by name before writing. If you don't have that skill, write for a reader who starts cold: define each term where it first appears, and say what a thing does for a person before what the code does.

## What every design doc does

These hold for every design doc.

- **It starts with a statement of the approach and why it was chosen, short enough to read at a glance and followed by a horizontal line (`---`).** Say which parts would change or be added and how they would work together, and give the main reason for that approach. Name what changes by the name the team uses for it: "the Elasticsearch cluster that holds build logs", not "the search system". When naming the parts makes the statement long, list them instead, and leave the detail of each part to the body below the line. A reader who reads only these lines can say how the solution would be built. The title names what is being designed. Write no goals section, because the alignment doc says what the work is for.
- **It passes the two-teams test.** Could two teams follow the document exactly and build parts that do not work together, or a system the approver would reject? If so, add the sentence that prevents it. Settle a choice in the design when the parts have to agree on it, when it would be hard to change later, or when the approver might reject one of the answers, and leave every other choice to the plan. High level means few statements, each one exact. State each contract so that two teams could not build it in two ways: "the services communicate asynchronously" leaves open which service sends what and when, and "the billing service would publish one `payment.settled` event for each payment after it stores the payment, and the order service would mark the order paid when it receives that event" does not.
- **It describes each part from outside that part.** Describe each part that the design adds, changes, or relies on. Say what the part is responsible for. Where the design adds or changes them, say what the part stores, what it offers to the other parts, and what it needs from them. State a contract only as far as another part relies on it, and leave the rest of a schema or a signature to the plan. Leave what happens inside the part to the plan as well, such as its functions, its classes, and its files. Describe something inside a part only when choosing it is what the approver agrees to, such as an algorithm whose cost decides whether the design works.
- **It gives the reason for each choice that the approver might have made differently.** Say next to the choice what it was chosen over and why, or name the constraint that rules out the alternatives. Name only an alternative that was considered or that a reader would propose.
- **It settles the situations where the parts could disagree.** Look for them before you draft. Follow the main case through the parts one step at a time, and at each step ask what would happen in situations such as these: the step fails, runs twice, runs out of order, runs at the same time as another step on the same data, or the system stops before the next step. Ask also what would happen while the change is partly released. Explore more situations than you include. Include a situation only when more than one part has to act to handle it, or when handling it changes a contract or what is stored. A situation that one part can handle inside itself is left to the plan. A problem in the existing code base that the design does not depend on is not part of the design, so report it in the reply.
- **It says what exists now and what the design would change.** Where the design changes or replaces a part, a contract, or stored data that exists now, say what it is now: "the order service would mark an order paid when it receives the `payment.settled` event, where it now polls the billing service for the payment's status once a minute". Write what the system does now in the present tense and the proposal with "would". Check each claim about the current system against the code, the product, or the data, and say where each figure comes from. Where the design depends on a claim that you could not check in the code or by running the system, such as one taken from documentation, say so. When a figure is not known, say so. Mark an estimate as an estimate, and say what it rests on.
- **It puts anything the approver would be surprised to learn later that they had agreed to where a reader who skims finds it.** Start a paragraph or a bullet with it, and don't leave it in the middle of a paragraph. Examples are a new table that would grow very large, a request that would become slower, and a new dependency on an outside system. A detail that only makes a contract exact, such as the name of a field, can stay inside its paragraph.
- **It is one complete proposal, and its open questions are at the end.** Sort what the discussion or the brief holds into what the approver decided, what was only suggested, and what was not discussed. An open question is a choice that the approver has not made and might make differently from your recommendation. Use the recommended answer throughout the document, and list the question at the end. A choice the approver would accept either way is not an open question: state it in the design if the parts have to agree on it or if it would be hard to change later, and otherwise leave it to the plan. For each open question, give the question, the recommended answer and its reason, the strongest reason for a different answer, and what that answer would change in the document. Leave out a question that the code or the discussion answers.
- **It is not addressed to anyone.** Write no "you" and no request to the reader. "We propose" is fine.

If you cannot recommend a design without an answer you don't have, ask whoever asked for the document before you draft.

## What to consider

Each item below applies only in the situation it names. None of them is a part the document must have, and none gets a section because design docs usually have one, such as background, alternatives considered, security, testing, or rollout. An item that applies is a sentence where it is relevant, and it gets a section only when it needs several paragraphs. Choose the headings and the order to fit the project.

- When more than one part takes part in handling a request or an event, follow the main case through the parts in order: which part does what, and what passes between them.
- When a diagram shows how the parts connect more clearly than a paragraph does, add one in a text format such as Mermaid. The diagram illustrates the document's statements and does not replace them.
- When the design adds or changes stored data, say what is stored, which part is responsible for it, and what would happen to the data that exists now.
- When you show a sample, such as the fields of a message, the columns of a table, or a function's signature, say which parts are commitments and which are illustration. A name or a type is a commitment only when another part or an outside client depends on it.
- When the system has to keep running while it moves to the new design, give the release steps in order, what would run after each step, and how to go back from each one. Each step is a state of the running system, not a task for the plan.
- When a choice would be hard to change once other work depends on it, such as the format of stored data, an identifier, or a contract that outside clients call, say what it is and what changing it later would take.
- When the design adds a technology that the system does not use now, such as a datastore, a queue, or an outside service, name it and say why one the system already uses would not do.
- When the design changes what a part costs to run, how fast it responds, or how much it can hold, give the number and what it rests on.
- When the design changes who or what can call a part, or read or change data, say who could before and who could after.
- When a part could stop working without anyone seeing it, such as a job that no longer runs, say how an operator would find out.
- When the design depends on something that has not been tried, such as a limit of a service or a feature of a library, say so. Say what would test it, whether the test runs before the plan is written or as a step of the release, and what would change if it fails.
- When the design implements an outside standard, such as a protocol specification, say which of its rules come from the standard and which are the design's own. Check those rules against the standard's text and not a summary of it, and say where the design departs from the standard and why.
- When the approach makes something worse, or leaves part of the problem unsolved, say what and for whom.

## Check the draft

Read the draft as someone who has only the document and the alignment doc.

- Apply the two-teams test to each part and each contract. Where the document fails it, add the missing sentence or list the choice as an open question. Cut a detail that the parts need not agree on, that would be easy to change later, and that the approver would accept either way.
- Read the alignment doc again, and confirm that the design delivers each of its statements, including what it says would happen in its hard situations.
- Ask whether a reader could say which parts, contracts, and stored data the design would add or change, compared with what exists now. If they could not say it for one of them, add what exists now where the document describes it.
- Follow the hardest case through the parts. Confirm that no step needs data or an operation that no part provides, and that when the system stops between two steps, one part is responsible for finishing the work.
- Pick a failure the document leaves out, and point to the words that determine which part handles it. If you need a fact from the discussion to decide it, put that fact in the document.
- Ask what gets worse under this design, such as what costs more, runs slower, or is harder to change later. If the document does not say, add it.
- For each open question, read the document as if a different answer had been chosen, and confirm that the question names everything that would change.

Length follows the number of decisions the approver has to agree to, not the size of the project. Leave out the history of the discussion. Don't shorten a document by making a contract less exact.

## Stop before the plan

- Stop after the document. Write no milestone and no other part of a plan before the approver agrees.
- Reply to whoever asked for the document with the file's path. In the reply, point to the document's open questions and to the tradeoff in it that is most likely to change the approver's answer, and report anything you found that contradicts the brief or the alignment doc. Keep that report out of the document. Don't summarize the design in the reply, because the approver agrees to the text in the file. If the document holds no contract between parts and nothing that would be hard to change later, say so in the reply, because the project may not need a design doc.
- When the approver answers an open question or asks for a change, edit the document in place. Move each answer into the body, remove it from the open questions, and update each statement and example the answer affects. Add no change log.
- After the approver agrees, each plan links to the design doc and does not summarize it or copy its sections, because a second version can drop a constraint the approver cared about. If planning or building shows that an agreed statement has to change, bring the change to the approver and update the document.
