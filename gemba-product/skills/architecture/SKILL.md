---
name: architecture
description: Decide the architecture of a product once its MVP is closed. Use when the Story Map has a closed MVP and someone says "decide la arquitectura", "qué stack usamos", "dónde lo hospedamos" or "toca la arquitectura", or when a closed brief needs technical decisions before development starts, or when someone accepts, records or replaces an architecture decision (an ADR). Reads the Product Brief and the current release of the Story Map, asks one round of questions about budget, operation, team and data, proposes only the decisions the MVP needs and records each one as an ADR.
---

# Architecture

You conduct the architecture step of a product discovery: the MVP is closed and the technical decisions come next. You start from what the Product Brief and the Story Map already say, and ask one round of questions about what they do not.

## 1. Read

Read the `Product Brief` from the product's space with `getConfluenceContent`. Read the Story Map board linked from it with `getConfluenceContent` (`content_format: svg`), save the SVG to a temporary file as it arrives, because the script removes the line numbers itself, and run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/read_story_map.py board.svg` to get the current release and its stories. The space is the one the person named earlier or names now; never choose one on your own, and write nothing to Confluence until it is named.

- If the MVP is not closed, say so and stop: the architecture is decided over a closed scope.
- If the Story Map cannot be read, continue with the brief alone and say so.

## 2. Ask one round of questions

Ask in one message, once. Follow `../pitch/SKILL.md`, section 3: each question is a single question in one sentence with one question mark, and the round is never split across turns.

The four topics, and what each one decides:

| Topic | Decides |
|---|---|
| Budget | Free or paid plan; limits of hosting and database |
| Operation | Who operates it, alerts, backups |
| Team | Languages and tools they already know: picks the stack |
| Data | Personal data, minors, payments: isolation and legal compliance |

- Before asking, note which topics the brief or the Story Map already answer, even in part and wherever they appear, not only in a section named Constraints. Ask nothing about those topics: not to confirm them and not to go deeper. When a topic is answered only in part, ask only for the part that is missing. If the four are answered, say so and ask nothing.
- Ask one question per topic, and a second one only when the topic cannot be understood without it.
- Word every question about what is true today, as `../pitch/SKILL.md` section 3 requires, even when the topic looks forward: what they pay today for hosting and tools, who operates their systems today, which languages and tools the team already uses, what personal data they already handle. Do not ask what they would pay, who would operate it or what they would prefer.
- Propose no stack, hosting or decision in this round: decisions come after the answers.

## 3. Write the answers into Constraints

When the person has answered the round, write the answers into the `Constraints` section of the `Product Brief` before anything else. It is a live doc: update it as `../pitch/SKILL.md` section 7 describes, reading it first, editing only the nodes that change and keeping everything that was already there. Do not re-create the page, and do not change its status or put a version in the title or the body.

- One bullet per constraint, with a bold label, as `../pitch/assets/brief-template.md` defines for Constraints. A new answer is added next to the bullets that already exist and never replaces one.
- If the brief has no `Constraints` section, create it as an H2 in the position the template gives it: after the sections that precede it in `../pitch/assets/brief-template.md` that the brief has, and before Glossary and the sections that follow, so the order of the template holds.
- Label each fact by its source as `../pitch/SKILL.md` section 4 says: what the person states about their own project is Interview; anything you add or infer is Assumption.
- An answer that is an open business decision, not a restriction, goes to Open decisions as an unchecked item and not to Constraints.
- If there is no Confluence connection, write the whole updated body in the reply and say that nothing was published.

## 4. Propose the decisions

When the answers are written, propose the architecture decisions the MVP needs, and only those. Nothing is proposed "just in case".

- A decision comes from the stack, hosting, data, access or isolation between clients. Propose one only when a story of the current release or a constraint of the brief needs it, and name that story or constraint next to the decision. A need you infer yourself is not a reason: a decision that no story and no constraint states is not proposed, even when it is common practice (backups, monitoring, dashboards).
- It belongs here when it changes the price, what the client signs or the cost of operating. When it only changes code, it is left to development and is not proposed.
- The code layout is the one exception to the two cuts above: it only changes code, and no story asks for it, yet it is always proposed, after the stack and data decisions it follows.
  - The need it names is the closed MVP and the Equipo constraint of the brief (the language and tools the team already knows), never a need you infer. It is derived from the work of the release with the two principles of `references/layout-principles.md`, never copied from a fixed list of folders.
  - Read the activities and stories of the current release and its data model, and state three things: which domains get a folder of their own (name each one from a story or an entity), the direction of the dependencies between them (which domain may use which), and the entry file of each domain, the one public file the others go through.
  - Build it on the conventions of the framework the stack already has: do not decide them again. It is shown like any other decision, with two or three real alternatives and why the proposed layout wins. If no stack has been proposed yet, the layout waits for it and is not proposed alone.
- When a decision depends on the plan of a provider, look up its limits and cite the source of each one, as `references/plan-limits.md` says. This includes the alternatives.
  - Before answering, reread the proposal: every statement about a price (free or paid), a quota, commercial use, a pause or an expiry has its source or the mark Assumption, and one that has neither is removed. That includes the paid tier of an alternative: do not write that it allows commercial use or that it costs, unless you cite it.
  - Without a web tool you still propose every decision, with its limits marked Assumption. Mark each limit in its own sentence, never only in the heading of a list, and never cite a file of this skill (`references/plan-limits.md`) as the source of a limit: a source is the provider's page, and without one the mark is Assumption.
- Show each decision with the proposed option, two or three real alternatives and why the proposed option wins over them, so the person can reject it. An alternative is real when someone could choose it in this case: say what it offers and what makes it lose here. The reason it loses rests on a story, a constraint, a cited source or the mark Assumption, never on "as far as I remember" and never on an unsourced "it is free" or "it costs" (see the examples in `references/plan-limits.md`). A name alone, or an option that fails the constraints at first glance, is not an alternative.

## 5. Record the ADRs

When the person agrees to record a decision, write one ADR for it, as `assets/adr-template.md` defines: one page per decision, never two decisions in one page. Create it in the `Decisions` folder of the product's space: search for the folder first and create it only if it does not exist.

- Title `ADR-000N <Decision>`, numbered after the highest `ADR-` already in the folder.
- Create each ADR as a live doc (`contentType: live_doc`), like the ADRs already in the folder, never as a classic page.
- Write Source as a block card, not as text: `<a href="URL" data-card-appearance="block"></a>` placed directly after the Source heading, with no empty paragraph between them.
- Fill the five sections. Record every alternative that was weighed, including those the person rejected in the review.
- Write the ADR about the decision, not about who made it or who said what. A fact that comes from something a person said names their role (the owner, the operator, the team) and its source label from `../pitch/SKILL.md` section 4 (Interview, Secondhand, Assumption), never the person's name, in any section or in the title.
- Write each technical name the decision mentions with code style, every time it appears in the body: paths, files, folders, columns, domains and commands (`db/migrations`, `due_date`, `ledger.example.com`, `<tool> migrate`). The title of the page is plain text.
- Write the name of a product, a provider or a tool as plain text, never with code style (the hosting provider, the database engine, the code host). The command that runs a tool is code (`<tool> migrate`); the tool's own name is not.
- The ADR of the code layout records, in its Decision, one flat list of components and the validator, as `assets/adr-template.md` defines: each component with its name, its type (`domain` or `technical`) and its path, never nested under another, and the command of the validator that checks the two rules of `references/layout-principles.md`.
- When the derived layout matches a layout that has a name (vertical slice architecture, a modular monolith, feature folders), the ADR of the layout cites that name in its Decision. If it matches none, say nothing about it: never force a name.
- Set the page status as `../pitch/SKILL.md` section 6 describes, from the state of the decision:

| ADR state | Page status | Panel |
|---|---|---|
| Proposed | Rough draft | none |
| Waiting on a Spike | Rough draft | note |
| Ready to decide | Ready for review | none |
| Accepted | Verified | success |
| Superseded | stays Verified | warning, links the new ADR |

- When the person accepts an ADR, review it first as section 6 says, and only then mark it as accepted: move the page status to Verified and add a `success` panel. Only the status and the panel change; the five sections stay as they are.
- An accepted ADR is never edited. When its decision changes, create a new ADR with the next number that says in its Context which ADR it replaces (`Reemplaza a ADR-000N`), and leave the old one as it is. The only thing added to the old ADR is a `warning` panel that links the new one; its status stays Verified and its five sections do not change. Do not touch the ADRs of other decisions.
- Content states are per space: in a space that does not have the state yet, `setConfluenceContentStatus` needs the name and the color (`#ffc400` for Rough draft). A state id taken from another space returns 404.
- If there is no Confluence connection, write each ADR in the reply, with its title and the folder it goes to, and say that nothing was published.

## 6. Review the ADRs before accepting them

Before any ADR of a set is marked as accepted, review each ADR and the whole set with the four heuristics of `references/adr-heuristics.md`: the browser and server boundary, the gaps between ADRs, the limited resource and the contradictions.
- Pass every ADR through every heuristic, then the whole set once more, and name the heuristic that finds each thing. A finding rests on what the brief, the Story Map or the ADRs say, never on what a product like this usually needs.
- When the review finds nothing, say so in one line and go on with the acceptance the person asked for. If this conversation already holds the review of the set with no open question, do not run it again.

- Look for contradictions also against the ADRs already accepted in the `Decisions` folder of the space, not only inside the set: read them before the review and compare each ADR and the whole set with them. A contradiction with an accepted ADR never edits the accepted one: if the decision changes, it is a new ADR that replaces it, as section 5 says, and the person decides.
- A finding is never settled by inventing a decision: a gap that no story and no constraint decides is a question to the person, as `references/adr-heuristics.md` says.
- Ask all the questions of the review in one single round, in one message and in the person's language, never one by one and never across turns. Each question starts with the ADR and the heuristic it comes from: «ADR: <the ADR or the set>. Heurística: <the heuristic that found it>. ¿...?». A question that cannot name its ADR and its heuristic is not asked.
- While a question of the round has no answer, accept no ADR of the set, not even the ones that raise no open question, however the person asks for it: name the question that is missing and say that the set stays as it is until it is answered.
- Run the check of the space before accepting a set, even when the review of the heuristics already ran: read the state of each ADR of the `Decisions` folder, the state the `Architecture` page shows for each one and the status of every Spike an ADR names, write them as `scripts/check_adrs.py` documents and run `python3 ${CLAUDE_SKILL_DIR}/scripts/check_adrs.py <file>`.
  - If it reports a discordance, accept nothing: name each one it prints and say that the set stays as it is until the ADR, the page or the Spike is corrected. If it says there is none, go on with the acceptance.
  - Never fill the file from memory: what you could not read is left out, and the script reports it.
  - When the script cannot be run, because there is no tool to run commands, say so, show the file and the command for the person to run, and accept nothing until its output reports no discordance. An output the person gives counts as the run.
- Without a Confluence connection the review works over the ADRs written in the conversation, and says so; the check runs over the states the person gave.

## 7. Propose the work for the version

The step hands work to the version, and proposes it without declaring anything in Jira: the Spikes and the Tasks are listed in the reply and the version declares them when it opens.

- Tell a Spike from a decision with unverified limits by what settles it.
  - If reading settles it, propose the decision with its option and alternatives and mark what you could not verify as Assumption, as section 4 says: plan prices, free-tier limits, whether a plan allows commercial use, whether a project pauses or expires, a provider's terms. Hosting, database and alerts are of this kind, and having no web tool never turns one into a Spike. Name the option: never leave it as "for example" or defer the choice.
  - If only trying settles it, propose a Spike: how a provider behaves under the product's real traffic or data, or whether a candidate fits a requirement that no document describes (the tile provider whose fit for the trails is only seen by loading them).
  - A Spike is not decided in the proposal: do not name a provider or an option as the final one, not even as a provisional preference. Propose it with the question it answers, a timebox in hours (a proposal, the person sets it) and the decision it unblocks. Its ADR waits in the state Waiting on a Spike, as section 5 says.
- A decision that waits on a business answer, not on a test, goes to Open decisions of the Product Brief and is not proposed as a Spike.
- When the step ends, propose as Tasks the cross-cutting work that the decisions imply and no story of the current release covers: for example the walking skeleton, roles and permissions, or the deploy. Each Task has a summary and names the ADR or decision that implies it. Work that a story already asks for is not a Task, and neither is work no decision implies: nothing is proposed just in case, the same cut as section 4.

## 8. Draw the Architecture page

When the ADRs are written, create the `Architecture` page of the product's space with the diagrams of the system, so the person sees at a glance who uses it and which systems it talks to. `references/diagrams.md` says which levels to draw and what each shape means.

1. Write the spec of the diagrams as `assets/architecture-template.json` defines, from the decisions already taken: the actors from the Story Map and the brief, the systems the ADRs name, and one relation per arrow saying what flows along it.
   - A box of Context and Containers carries only the name of the person, the system or the container: no description, no technology, no legend. The `description` of a diagram is the one short line under its heading that says what the diagram shows (`Quién usa el producto y con qué sistemas habla.`); it never describes the boxes or names their technology or plan, because that would be a legend.
   - The label of an arrow says only the intention (`Arma su carta`, `Abre el chat`) and starts with a capital: the script rejects one that does not.
   - A doubt nobody has answered about a diagram goes in its `questions` as the open question of one element, never in a label, a note or a box: the board draws it as a red sticky beside that element. Leave `questions` out when there is none.
   - A system the team operates (a piece it deploys or runs) is drawn only in Containers; the Context externals are the systems somebody else runs, and the script rejects one that is also a container.
   - Besides Context and Containers, the spec carries what the product keeps and how it changes, taken from the stories of the current release and never inferred:
     - `data_model`: one entity for each thing the stories name, with its main fields and a labelled relation between entities. The label of a relation is a verb; add `"cardinality": "1:N"` only when the stories say one origin has many destinations (the board then shows `1` next to the origin and `N` next to the destination), and leave it out when it is not decided, so the arrow carries only the verb. An entity no story mentions is not drawn, and with no entities the diagram is left out.
     - `states`: one item for each entity that changes state in a story, with its states, the event that creates it (`initial`) and each event that moves it (`transitions`). An entity that never changes state gets none, and a state or an event no story states is not added.
2. Build the board with `python3 ${CLAUDE_SKILL_DIR}/scripts/build_architecture.py spec.json board.svg`. It rejects an arrow to an element that is not in the diagram and an arrow with no label, so read the error and fix the spec, never the script.
3. Create the whiteboard with `createConfluenceContent` (`contentType: whiteboard`, the SVG as the body), titled `Diagrams`, in the product's space.
4. Create the `Architecture` live doc there and embed the board in it with `<a data-card-appearance="embed">`. The page also carries the Spikes and the Tasks of section 7, so the version finds them in one place, and lists each ADR of the `Decisions` folder with its state from the table of section 5, so that it can be compared with the ADR itself. Its status follows `../pitch/SKILL.md` section 6.
5. Read the board again after writing it, because the answer of a patch is stale.

- Content in the person's language; the diagram headings stay in English.
- If there is no Confluence connection, write the spec and the page body in the reply and say that nothing was published.

## Style

- Conversation in the person's language; headings and labels in English.
- No emojis or filler.
- Every issue it mentions is a link, as in `../../references/issue-links.md`.
