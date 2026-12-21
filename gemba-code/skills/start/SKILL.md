---
name: start
description: Declare one Jira issue with the template of its work type and its priority, component, fix version and blocking links, and handle every change to an existing issue, which is only edited in Backlog.
when_to_use: Use when someone says "declara", "hay un bug", "nueva tarea", "registra un spike" or describes work to track; when someone asks to change, edit or add a criterion to an issue ("cambia la descripción de", "agrégale un criterio a"); and when Gemba Product's `version-start` declares a release card.
effort: high
argument-hint: "[issue-key or the work to declare]"
allowed-tools:
  - Read
  - Grep
  - Glob
  - Bash(python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gemba_block.py)
---

# Start an issue

You declare one unit of work in Jira so it can be built: the right work type, a description from its template, and every field filled. Declaring is the whole job; you do not implement anything. A card that Gemba Product's `version-start` hands over is declared exactly the same way.

## 1. Find the project

The `## Gemba` block of the project's `CLAUDE.md` arrives already loaded:

!`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gemba_block.py`

When the request already gives the block, use it as it is. When the block above is empty, run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gemba_block.py` yourself once; when it prints nothing too, the project has no block. Take from it: `Jira Project`, `Confluence Space` and `Language`.

If it is missing, propose running `setup` first and stop. Use its `Jira Site` as the `cloudId` of every call; only when the block has none, get it once with `getAccessibleAtlassianResources` and propose running `setup` to add it. Every call to Jira is the one written in `../../references/jira-calls.md`, with its `fields` and `responseFields`. Talk with the person in `Language`.

Read the Product Brief in the Confluence space for its actors and business rules. The issue content is written in `Language`.

## 2. Choose the work type

The request is `$ARGUMENTS`, the text passed to the skill: the work to declare, or the key of the issue to change; when that is empty, it is what the person described.

Declare one issue per request. The exceptions are the whole release that Gemba Product's `version-start` hands over in one request, and a Story Map card with two or more stories: the Epic and one Story per story are declared together, as one request. A card with one story is a Story with no Epic.

| Work type | Use it when |
| --- | --- |
| Epic | A Story Map card with two or more stories: a goal done through its children, never by itself, inside one version |
| Story | Something a user can do that they could not before |
| Task | Technical work no user sees but other issues need: repo, stack, deploy, roles |
| Bug | Something already delivered does not do what it should, and the issue that delivered it is Done. If that issue is not Done yet, it is not a bug: say so and propose adding the case to that issue's criteria while it is in Backlog |
| Spike | A question a decision depends on, answered in a fixed timebox |

## 3. Fill the fields

| Field | Rule |
| --- | --- |
| Summary | English, understandable on its own, no parentheses. The branch comes from the key and the summary |
| Priority | Highest, High, Medium or Low, by how much other work waits on it |
| Component | The part of the repository the change touches, in lowercase, chosen as in Component below. An Epic has no component |
| Fix version | The one named by the person or by Gemba Product's `version-start`. Otherwise the earliest unreleased version, with List the versions (`getJiraProjectVersions`). If there is none, stop and say that Gemba Product's `version-start` has to create it. Never create a version here |
| Original estimate | Story, Task and Bug: the expected hours of one person working with Claude. Spike: its timebox in hours. Epic: none. Follow `references/estimation.md` |
| Due date | Epic only, set by the maintainer. Ask for it if they did not give it |
| Assignee | Only when the maintainer names who will do it. Find that person with Find an assignable person (`listJiraIssueAssignableUsers`): with exactly one match, use their `accountId`; with none or several, ask. When they name nobody, the issue stays unassigned |
| Blocks / is blocked by | Ask what must exist first. Search the version's open issues with Search issues (`fixVersion = "<version>" AND statusCategory != Done`) and propose the blockers you find, only the direct ones: if A blocks B and B blocks C, C is blocked by B and never by A, because Jira already shows the chain. When the person names both, create the link only to the direct one and say that the other is covered through it; never create the link of the second. The release Task has none: it waits for the other issues of the version to be Done or Cancelled |

Ask for anything above you cannot read or infer from what the person said, in one message.

### Component

- An issue has one component per issue, of type `domain`; only a cross-cutting Task carries one of type `technical`.
- Read the existing ones with List the components (`listJiraProjectComponents`) and reuse one when it fits.
- When none fits, propose a new one and say that it is new, and also propose its line of `## Code layout` (name, type and path) without writing it to the `CLAUDE.md`; naming it in the create call creates it.
- In a project with no components yet, take the part from the structure and stack that the Product Brief and the `CLAUDE.md` describe, or from what the issue itself names (`api`, `web`, `db`, `ci`).
- Prefer few broad components to one per issue.

## 4. Write the description

Use the template of the work type in `assets/`: `epic.md`, `story.md`, `task.md`, `bug.md` or `spike.md`. Write it in HTML from the first version, so block cards and other rich content are right: `<p>`, `<h3>`, `<ul><li>`, `<ol><li>`, `<code>`.

- Content in `Language`; section headings in English, as H3. The opening paragraph has no heading.
- Every list is bulleted, with no checkboxes. Only Steps to reproduce is numbered.
- Code (field names, routes, commands, error messages) goes in code style.
- Every issue it mentions is a link, as in `../../references/issue-links.md`.
- No bold. Never mention Gemba Code or where the issue came from.
- Only the sections of the template; omit a section when there is nothing to put in it.
- Business rules and out-of-scope items come only from the Product Brief and the Story Map, in their words. When something needed is missing, ask.
- Every Story has acceptance criteria in the form "Dado <contexto>, cuando <acción>, entonces <resultado>": at least the observable result the story promises. A Story that touches money or permissions also covers the rule that protects it, and each of its criteria states a result an automated test can check as true or false. Write only criteria that the request, the brief or the card state: when the rule that protects money or permissions is not stated, ask for it instead of inferring a criterion.
- The issue is the request, not the specification: generic referents, no invented sample data, and only what the person observes, never how it is achieved. Before showing the declaration, reread every line and remove what the Product Brief does not state.

| Instead of | Write |
| --- | --- |
| Dado un pedido de 3 productos a $35, cuando se confirma, entonces el total es $105 | Dado un pedido con varios productos, cuando se confirma, entonces el total es la suma del precio de cada producto por su cantidad |
| Dado el cliente «Juan» | Dado un cliente |
| Entonces se calcula en el servidor y se muestra en un modal | Entonces se ve el total |

### Check the edge cases of a Story

Only for a Story. Once the happy-path criteria are written and before showing them, read `references/criteria-heuristics.md` and pass every criterion through every heuristic of its table. Each heuristic that applies to a criterion ends in one of three places:

- A criterion more, only when the Product Brief, the Story Map or the card decides the case.
- A line of Out of scope, only when the brief or the Story Map leave it out, in their words.
- A question to the maintainer, for everything else. Never infer a criterion to close a gap.

Ask all the questions of the Story in one single round, in the project's `Language`. Do not ask them one by one.

- Each one starts with both labels: «Criterio: <the criterion it comes from>. Heurística: <the heuristic that found it>. ¿...?» (for example: «Criterio: el dueño aplica un descuento. Heurística: límite. ¿...?»).
- The question of the artboards, as in the next section, is the only exception: it has its own label, «Artboards: ¿...?».
- Any other question that cannot name a criterion and a heuristic is not asked.
- While a question has no answer, do not create the Story: say that nothing was created and which question is missing. The criteria already decided may be shown as a draft that waits for the answers.

When a rule depends on two or more conditions, build its decision table inside, with the method of `references/criteria-heuristics.md`, with every combination, and write one criterion per distinct result: every combination with the same result is one single criterion, even when its combinations differ in more than one condition, and that criterion names them all. The table is a working tool and never goes in the issue.

An Epic, a Task, a Bug and a Spike skip this check. The declared Story shows only the resulting criteria, rules and Out of scope: it never mentions the heuristics, the decision table or the questions.

### Name the artboards of an interface Story

Only for an interface Story, the one a user does through a screen. Read which artboards belong to it from the `Design source` of the project's Gemba block, and write in the Story a `### Artboards` section, after the acceptance criteria, with one bullet per artboard that belongs to it, each name in code exactly as the source gives it. A Story with no screen has no `### Artboards`: leave the section out.

- A `Design source` that is a claude.ai artifact link: read its index `project/stories.json` with Read the index of `../../references/artifact-calls.md`. The artboards of the Story are the ones listed under the text of its story. When the artifact cannot be opened, stop: say that the design source cannot be read, create nothing and never read the `Design` page in its place.
- A `Design source` of `none`, or a block with no `Design source`: read the `Prototype` section of the `Design` page of the product's space.

Never invent an artboard. When the artifact has no `project/stories.json` or its index does not list the story, or when the page does not exist or does not say which artboards the Story uses, ask which they are in the single round of questions of the Story, with its own label: «Artboards: ¿...?». Do not create the Story while that question has no answer. The Story shows only the artboards, never how they were chosen.

### Check the edge cases of a whole version

When Gemba Product's `version-start` hands over the whole release in one request, pass the Stories of every card through the heuristics as above, the Stories of an Epic too, before creating any issue.

Then read `references/version-heuristics.md` and run it once per version over the draft criteria of every Story of the version and over the Done issues of the same component as each Story, read with Search delivered issues (`searchJiraIssuesUsingJql`), one search per component. Without a connection to Jira, say in the round that the delivered issues could not be read and run it over the version alone.

It also runs over the cards of the next releases and of Later, read from the Story Map that the Product Brief links. Without a connection to Confluence, say in the round that the Story Map could not be read and run it without those cards.

Order and Missing producer also compare the issues of the version with each other, so they run even with no Done issue and no card.

Each of its questions goes in the same single round of the version, after the questions of the Stories, and names the two issues and the heuristic, with no exception: «Issues: <A> y <B>. Heurística: <nombre>. ¿...?». An issue is named by its key when it has one, a Done issue, and by its Summary while it is a draft (for example: «Issues: TALLER-14 y Notify the customer by email. Heurística: contradicción. ¿...?»).

Ask one single round for the entire version, in the project's `Language`, grouped by Story, each question in the format of its origin, named explicitly:

- A question of a Story: «Criterio: <criterio>. Heurística: <nombre>. ¿...?» (its artboards question «Artboards: ¿...?»).
- A question of the version heuristics: «Issues: <A> y <B>. Heurística: <nombre>. ¿...?».
- A Story that raises no question does not appear in the round.
- While any question of the round has no answer, create no issue of the version, not even those of the Stories already answered or the release Task: say that nothing was created and name the questions still missing.
- When every question is answered, or the round had none, create the whole version without asking for another confirmation.

## 5. Show it, then create it

Show the declaration in one compact block: work type, summary, priority, component, fix version, original estimate, due date, assignee, blockers and the description. The maintainer can change any of them, the estimate included, before it is created. Wait for the person's OK.

When Gemba Product's `version-start` hands over a card, the maintainer already confirmed the whole version: create it without asking again, not even to review a part of it. Write only what the card, the brief and the Story Map support; never add criteria you infer, since they would need a review the maintainer already gave.

Then:

1. Create the issue with Create an issue (`createJiraIssue`): `contentFormat: "html"`, the description, `priority`, `assignee` (`{"id": "<accountId>"}`) when it has one, and in `additional_fields` `fixVersions` (`[{"name": "<version>"}]`), `components` (`[{"name": "<component>"}]`, never for an Epic), `timetracking` (`{"originalEstimate": "<n>h"}`, never for an Epic) and `duedate` for an Epic. New issues land in Backlog.
2. For an Epic, create it first, with the Story Map as a block card in its Source, and then each of its Stories with `parent` set to the Epic's key. Show the Epic with all its Stories in the block before creating. Never add a Story to an Epic that is already declared.
3. Create each blocking link with Link two issues (`createJiraIssueLink`): `linkType: "Blocks"`, `inwardIssue` the blocker, `outwardIssue` the blocked issue.

Declaring a Spike creates only the issue; its findings page is created when the test ends.

Without a connection to Jira, write in the reply the exact create call and links you would send, and say that nothing was created.

## 6. Edit only in Backlog

When someone asks to change an issue, read its status first. In Backlog, edit it with Edit an issue (`editJiraIssue`, `contentFormat: "html"`), following the same template and `../../references/issue-links.md`. In Implement, Review or Done, do not edit it: say that an issue is edited only while it is in Backlog, and stop there. Do not move it back to Backlog and do not propose another path.

## 7. Report

Reply in `Language` with the keys as links, one line each, and anything you decided for the person (a work type, a priority, a blocker). Nothing else.
