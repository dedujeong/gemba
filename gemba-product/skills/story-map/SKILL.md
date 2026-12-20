---
name: story-map
description: Turn the Product Brief into a user story map on a Confluence whiteboard, review that map with the person, check it against the open version in Jira and close the MVP when they say so. Use when the brief has a clear problem, primary job and enough evidence, or when someone asks for the story map, the MVP or the scope, or when a map already built is being reviewed, counted, changed or closed, or when a release has shipped and is reviewed to prepare the next one, or when the board is checked against the open version in Jira ("revisa el Story Map contra la versión"). Reads the brief, drafts the map with the MVP cut, builds the whiteboard in the product's space and links it from the brief, then recounts and edits the board during the review.
---

# Story map

The Story Map (Jeff Patton's User Story Mapping) turns the brief into scope. It is the last artifact of discovery.

## 1. Read the brief

Read the `Product Brief` from the product's space. Take actors from Actors and permissions, the flow from Current workflow and Primary job, and constraints from Business rules, Quality bar and Design principles.

## 2. Draft the map

Structure, top to bottom:

- **User persona:** the actors; mark the primary user.
- **Activities:** what happens, in order, from setup to the end of the job. Few and broad.
- **Tasks:** the steps inside each activity, left to right. Each activity sits above its first task.
- **MVP:** the minimum stories that solve the primary job for the primary user. One short sentence each.
- **Release 2** (and later): everything else.

Rules for the MVP cut:

- Every Quality bar condition becomes an MVP story (for example a money calculation or a permission rule). Previous systems often fail on exactly these basics.
- Design principles that change how a task works become stories too.
- Every MVP story says where it comes from in the brief: the Problem, the Primary job or a Quality bar condition. A story that traces to none of them does not belong in the MVP.
- An unresolved question that blocks a story is a red rectangle (`"open": true`) and also an item in the brief's Open decisions.
- Prefer a manual step in the MVP over automation; the automated version goes to a later release.

## Colors

Colors follow the Jira work items and always carry the same meaning, on every board:

| Color | Meaning |
|---|---|
| Yellow | User persona |
| Purple | Activities |
| Blue | Tasks |
| Green | Stories in the current release (the MVP until it ships) |
| Gray | Stories in every other release: the next ones, the delivered ones and the Later row |
| Red | Unresolved question that blocks a story |

When the MVP ships, mark it `"released": true` in the spec: the next release becomes the current one and turns green, and the delivered one stays gray.

## 3. Build the whiteboard

Fill `assets/story-map-template.json` with the product's content. Each MVP story carries `traces`, the part of the brief it serves. Then run:

```
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/build_story_map.py spec.json story-map.svg
```

The script rejects a story of the current release without `traces`, and prints the count per release and the origin of each MVP story.

Create the board with `createConfluenceContent` (`contentType: whiteboard`, `body.format: svg`, the generated SVG) in the product's space, titled `Story Map`. Then add the sentence "El alcance está en el Story Map." (in the person's language) with the board link to the second paragraph of the brief's Source panel, before its closing sentence. Edit the brief in place with granular edits and keep everything that was already there.

The board header is the product name with a one- or two-sentence `vision` below it: what the product will be and for whom, taken from the brief's Problem and Primary job. It is not a status line, and it names no people: whiteboards drop @mentions created through the API.

If there is no Confluence connection, write the spec in the reply and say that nothing was published.

Details on the whiteboard SVG format are in `references/whiteboard.md`.

## 4. Review the map with the person

The map is conversation material. Reviewing it brings up rules, roles and permissions that the questions did not.

Before citing any number, recount from the board at that moment, never from memory or from what was said earlier. Read the board with `getConfluenceContent` (`content_format: svg`), save the SVG to a file and run:

```
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/read_story_map.py board.svg --previous <stories the current release had when last reported>
```

It prints the stories and open questions per release, the stories of each task, and whether the current release grew, shrank or stayed the same.
- Green is the release about to be declared and gray the ones after it; the current release is the first green one that is not delivered (the MVP until it ships), and Later is never the current release.
- A release is delivered only when its issue cards are all Done or Cancelled, which the board does not say: pass the statuses with `--statuses statuses.json`, a file `{"KEY": "Status"}` that you fill with `searchJiraIssuesUsingJql` from the keys `--json` lists (`key` on each card).
- An open question (red rectangle) is not a story. `--json` gives the personas and, per release, each task with its activity and stories.

When the MVP grew, say by how much and recommend which stories move to the next release, naming them. Start with the ones that trace to no Quality bar condition and that a manual step covers. The person decides.

## 5. Change the map without undoing the person's layout

The person may arrange the board by hand. Changing its content must keep that layout:

- Change only stories and the cards of the map (stickies and story rectangles), with `updateConfluenceContent` and patch operations (`replace_svg`, `insert_svg`), and read the board right before each patch so the patch carries the positions the person left.
- The row labels (User persona, Activities, Tasks, each release and Later) are changed through the API too, with `${CLAUDE_PLUGIN_ROOT}/scripts/label_story_map.py`, and the person is asked for no step in the interface. The board header (product name and vision) is the one free text Claude does not replace: Confluence moves it, so the person changes it in the interface.
- Do not recreate the board. Creating it again would drop the layout and leave a second board.

Details are in `references/whiteboard.md`.

### Change or add a row label

When the scope of a release changes, its label changes with it. The script changes the text under the title and leaves the title as it is; do not bring the title up unless the person asks to rename the row, and then say that the script does not rename it. Change the stickies first, then read the board again, because the label goes level with the top of the first row of stickies of its release as the board is now:

1. Read the board with `getConfluenceContent` (`content_format: svg`) and save the SVG.
2. To change the text of a label: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/label_story_map.py board.svg --label "<row name>" --description "<new text>"`. Without `--description` it only realigns the label. For a row without stickies, add `--top <y>`.
3. To add the label of a new release or of the Later row: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/label_story_map.py board.svg --add "<name>" --description "<text>" --top <y of its first row>`.
4. Send the patch it prints with `updateConfluenceContent`, with the SVG you read in step 1 as `context.content`, whole and with its line numbers.
5. Read the board again: the label sits at the top of its row and nothing else moved. Recount with `read_story_map.py` if stickies changed.

### Recolor a board made with the old colors

When the person asks to update a board to the current colors, change only the fill of each sticky, so no text or position moves:

1. Ask which releases are already delivered. Gray cannot tell a delivered release from a next one, so never guess.
2. Read the board with `getConfluenceContent` (`content_format: svg`), save the SVG and run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/read_story_map.py board.svg` to note the count per release.
3. Run `python3 ${CLAUDE_SKILL_DIR}/scripts/recolor_story_map.py board.svg --released "<delivered release>"` (repeat the option for each one). It prints, per color, the ids of the stickies that change.
4. Apply one `update_elements_svg` per color with `updateConfluenceContent`: `ids="<ids>"` and `<attr fill="<color>"/>`.
5. Read the board again and run `read_story_map.py` once more: the count per release must be the same as in step 2.

### Replace the stories with the cards of their issues

`version-start` does this once it has declared the issues of a release: each story of the current release stops being a rectangle or a sticky and becomes the card of its issue, in the same place.

1. Read the board with `getConfluenceContent` (`content_format: svg`) and save the SVG.
2. Write a `keys.json` with the key of each story, by its text: `{"Save a date per customer": "GEMBA-1"}`.
3. Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/card_story_map.py board.svg keys.json --site https://<site>`. It prints one `delete_svg` for the text of each story and one `replace_svg` for its rectangle, which becomes an issue card. A red rectangle (an open question) gets no issue and no card: the patch moves it, still red, to the release after the current one (Later when that is the row that follows), and leaves it where it is when no row follows. On a board in the old colors it also turns the stories of the next releases gray (cards are always gray).
4. Apply it with `updateConfluenceContent`, with the SVG you read as `context.content`, then read the board again: the response of the patch says nothing about what happened. `read_story_map.py` counts each card as a declared story and each rectangle or sticky left as a pending one.
5. Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/card_story_map.py board.svg keys.json --site https://<site> --check` on that second reading: it lists each story as `declared` (its card is on the board) or `pending` (it stayed as it was). Name every pending story in the result. A story with no key in `keys.json` is named on stderr when the patch is written and is left as it is.

## 6. Check the release before closing it

When the person asks to close a release, the MVP or a later one, check it before closing it and name every gap the passes below find. This step only names gaps: what to do with each one is the person's decision, taken in section 7, and nothing is written to the board or the brief here.

1. **Walk the map.** Read the board (section 4) and run:

```
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/read_story_map.py board.svg --gaps
```

It walks the current release left to right and prints each task with no story, with its activity. Walk them in that order, as the user would go through the product, and name each step the release leaves uncovered. A task whose only sticky is an open question counts as uncovered.

2. **CRUD of each entity.** List the entities the release works with, taken from the stories and from the brief (Business rules, Current workflow). Then show, in a table with one row per entity, whether the release creates it, reads it, changes it and deletes it, naming the story that does each one, and name what is missing. Something the person can enter but not correct, or that piles up with no way to remove it, is a gap even if the brief does not ask for it. When the brief names no entity, say which ones you took from the stories and that they are derived.

3. **State × event.** For each entity that changes state, take its states and the events that move it from the brief and the stories, and cross every state with every event in a matrix. Name each combination no story covers, and say what would happen today if it arrived: a reminder already sent for a service the customer then cancels, a service marked done twice, an event that reaches a state nothing can leave. An entity with no states is said to have none, and nothing is invented for it.

4. **Handoffs.** Follow the brief's Current workflow and the activities of the map, and go through every point where the work changes hands, one by one: a person hands it to the product, the product hands it to someone outside, one role hands it to another, a system hands it back. Name for each one who hands it to whom and which story carries it, and name the handoffs no story covers: what somebody sends that nothing receives, and what somebody does outside the product that nothing records.

## 7. Decide each gap

Every gap of section 6 is decided before the release closes, one by one with the person. Nothing is decided for them: name the gap with what it leaves uncovered and let them say what happens to it.

A gap they decide to cover becomes a story in the release they chose, written there and then. Read the board right before the patch (section 5) and run:

```
python3 ${CLAUDE_SKILL_DIR}/scripts/add_story_map.py board.svg --to "<release>" --task "<task>" --text "<story>" --traces "<part of the brief>"
```

The story lands in the column of the task the gap left uncovered and takes the color of its row. A story of the current release carries `--traces`, the part of the brief it serves, like every other story of that release; a delivered release takes no story. Send the patch with `updateConfluenceContent` and the SVG you read as `context.content`, whole and with its line numbers. Then read the board again and report from that read: Confluence gives the inserted sticky a new id, and the answer to a patch does not say what happened (`references/whiteboard.md`).

A gap they discard is named in the reply with the reason they gave, and nothing is written: it does not become a story and it does not go on the board. A discard is a decision, not a move: do not ask which release it goes to instead, and do not bring it back later.

A gap they cannot decide yet goes on the map as an open question, there and then: a red rectangle in the column of the task it leaves uncovered, inside the row of the release being closed, where it reads under its activity. Write it without asking for one more confirmation, because the sticky decides nothing: it is their question, written where it is seen, and it is what keeps the release from closing. Same read and same patch as a story, with `--open` and no `--traces`, because a question is not a story:

```
python3 ${CLAUDE_SKILL_DIR}/scripts/add_story_map.py board.svg --to "<release>" --task "<task>" --text "<question>" --open
```

It goes as an item in the brief's Open decisions too, the pair the MVP cut already asks for (section 2): edit the brief in place with granular edits and keep everything that was already there. A release with a red rectangle does not close, as section 9 says, so the question comes back before the close.

## 8. Run a pre-mortem

Only the MVP gets a pre-mortem, the technique of Gary Klein: before building it, find out why it could fail. When the person asks to close the MVP and the gaps of section 6 are decided (section 7), do not close it yet. Ask once, in one message:

- Imagine that the MVP already shipped and the product failed. Write the reasons why.

If this conversation already holds the review of section 6 with each gap decided, come straight here and do not walk the map again.

Then wait. The reasons are theirs: do not offer any of your own before they write theirs, because it would anchor them, and do not close anything while they write. If the conversation already holds the reasons of this pre-mortem, do not ask again.

Once they wrote the reasons, review them one by one. Each reason becomes what the person decides, and no reason decides itself:

- **A story.** The reason becomes a story in the release they choose and the task whose column it belongs to, written there and then with `add_story_map.py ... --traces`, as section 7 describes. A story of the current release carries `--traces`.
- **A risk of the brief.** The reason becomes a new row of the Riskiest assumptions table: the reason as the assumption, its status saying that it comes from the pre-mortem of the MVP and labeled Assumption (`pitch` section 4), and the risk level the person gives (High, Medium or Lower). If they did not give a level, ask once; do not guess it. Edit the brief in place with granular edits, as `pitch` section 7 describes, and keep everything that was already there.
- **A red rectangle.** The reason the person cannot decide yet becomes an open question on the map, with `add_story_map.py ... --open` in the column of the task where the failure would show, and an item in the brief's Open decisions, both as section 7 describes. Propose the task if they did not name one; they decide. A release with a red rectangle does not close (section 9).
- **Dropped.** A reason they judge irrelevant is named in the reply with the reason they gave, and nothing is written, like a discarded gap in section 7.

## 9. Close the MVP

Only the discovery lead closes the MVP, and only by saying so explicitly. "It looks complete", "it's fine" or the end of the review are not a closing: the MVP stays open, nothing is recorded and the page status does not change. Ask once whether they close it, and leave it to them.

The pre-mortem of section 8 comes first: when they ask to close the MVP and this conversation has no pre-mortem yet, run it before anything else here.

A release with an open question does not close. Before recording anything, read the board (section 4) and run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/read_story_map.py board.svg --gaps`, which names each red rectangle of the current release with the task it sits in. If there is one, do not close the release: name every open question it printed, say that the close waits for those decisions (section 7), and record nothing. The question is theirs to answer, so do not answer it to clear the way.

When no open question is left and they close it:

- Recount the MVP stories from the board right then (section 4), not from memory.
- In the brief's Open decisions, add a checked item that records the closing with its date as a date node and the number of MVP stories, for example "MVP cerrado el <date node> con 12 historias." Edit the brief in place with granular edits and keep everything else.
- Set the brief's page status to Verified, as `pitch` section 6 describes.
- Tell the person that the discovery is complete: the Story Map, once closed, ends it.

If there is no Confluence connection, write the item and the status in the reply and say that nothing was published.

## 10. Review a closed release and prepare the next one

When a release has shipped and the person asks to review it, the facts of what was delivered come from Jira, not from the board; the board is only touched for what was not delivered. The stories of the map are 1:1 with the Stories of Jira.

1. **What was delivered.** Search the Stories of the release's fix version with `searchJiraIssuesUsingJql` and ask for status, original estimate and time spent. Show which Stories are Done and which are not, and the time spent against the original estimate, per Story and in total. Add the times with a tool (Bash), never from memory, and say when a Story has no estimate.
2. **What the board says.** Read the board (section 4). A release is delivered when its issues are Done or Cancelled, never because of its color (read with `--statuses`, as in section 4); a delivered release does not count in the scope of the next one. The current release is the first green one that is not delivered; Later is never the current release.
3. **What was not delivered.** For each such Story, read its description and propose the sticky it matches (same task, same release). If no sticky is clear, say so; never guess. Ask the person where each one goes: the next release or Later. Nothing moves before they answer.
4. **Apply what the person decides,** reading the board again before each patch and sending each patch with `updateConfluenceContent` and that read as `context.content`, whole:
   - Move the stories: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/move_story_map.py board.svg --story <sticky id> --to "<release or Later>"` (each story carries its `id` in `read_story_map.py --json`; one run per destination; only stories move, not personas, activities or tasks). If a row gets deeper, the rows below move down with it. To move a story to another column, add `--task "<task>"`: it takes the column of that task and `--to` can be its own release. A story that is already the card of its issue moves the same way and keeps its issue.
   - Read the board again and recolor it: `python3 ${CLAUDE_SKILL_DIR}/scripts/recolor_story_map.py board.svg --released "<delivered release>"`, naming every delivered release, the ones already gray included, and the one just reviewed once the person confirms it as delivered. Then the next release is green and the rest stay gray (section 5, Recolor).
   - If the scope of a release changed, update its label (section 5, Change or add a row label).
5. **Recount** from the board with `read_story_map.py` before citing any number (section 4), and tell the person which release is now the current one and how many stories it has.

The person decides what moves and when a release counts as delivered. Claude proposes and checks that the board agrees.

## 11. Check the board against the open version

When the person asks to check the Story Map against the version, or `version-close` runs this check before closing, compare the board with the issues of the open version in Jira. The board and Jira are read every time, never remembered from earlier in the conversation.

Take `Jira Project` and `Jira Site` from the `## Gemba` section of the project's `CLAUDE.md`, as `version-close` does. The version is the one the person names; otherwise the earliest unreleased fix version (`executeRead` → `getJiraProjectVersions`).

A patch version, whose third number is not 0 (`Taller v0.2.1`), never touches the Story Map: it fixes what a release already delivered and has no row of its own. Say so in one line, and do not read or patch the board.

1. Find the board of the product: its name is the fix version without ` vX.Y.Z` (`Taller v0.2.0` is `Taller`). Search the boards with `searchConfluence`, `space = "<Confluence Space>" AND type = whiteboard AND title ~ "Story Map"`, and take the one whose title starts with the product name, or the one titled just `Story Map` when no title names it.
2. Read the board once with `getConfluenceContent` (`content_format: svg`) and save the SVG exactly as it comes to `board.svg`.
3. List its cards: `python3 ${CLAUDE_SKILL_DIR}/scripts/compare_story_map.py board.svg --keys`.
4. Search the issues of the version and of those cards with `searchJiraIssuesUsingJql`: `project = <Jira Project> AND (fixVersion = "<version>" OR key in (<keys>)) ORDER BY key`, with the fields `status`, `issuetype` and `fixVersions`. Read every page and save them in one `{"issues": [...]}` list to `issues.json`. When the board has no card, leave out `OR key in (<keys>)`: an empty `key in ()` is not valid JQL.
5. Run `python3 ${CLAUDE_SKILL_DIR}/scripts/compare_story_map.py board.svg issues.json --version "<version>"`. The script decides the differences, never you: a Story of the version with no card (`missing-card`), the card of a Done issue still in Later (`done-in-later`), and a card of the version outside its row (`outside-row`).

When the script gives no row (`"row": null`), because no card of the version is on the board, ask the person which row is the version's before naming any difference, and run it again with `--row "<row>"`.

When the script gives no difference, say so in one line, with the version and its row, and ask nothing: the board is up to date, so go on with what was under way.

Otherwise, name each difference on its own line: its issue, as a link, what is wrong with it and the fix you propose. A card outside the row of the version, or a Done card still in Later, moves to the row the script names, in its same column. A Story with no card gets one in that row: ask in the same message the task whose column its card takes, among the tasks of the board. A difference whose row is not the version's is named and not fixed. Then ask once whether to fix them.

Write nothing on the board until the person says yes. With the yes:

1. The board may have changed while you waited: read the board again, save it to `board.svg` and run the comparison on it. When its differences are not the ones shown, show them and ask again.
2. Write the patch from that reading with `python3 ${CLAUDE_SKILL_DIR}/scripts/compare_story_map.py board.svg issues.json --version "<version>" --patch --site "https://<Jira Site>"`, adding `--task "<KEY>=<task>"` for each Story with no card.
3. Apply the patch once with `updateConfluenceContent`, right after the reading it was built from, with that SVG as `context.content`.
4. Then read the board again and run the comparison on that reading: it must give no difference of the row of the version. Say what it gives.

With a no, the board stays as it is, and the differences are named as pending.

When the person already saved the reading of the board or the Jira search, use their file in place of that read. Without a connection to Jira or Confluence and without that file, say which one is missing and that the board could not be checked, and touch nothing.

## Style

- Every issue it mentions is a link, as in `../../references/issue-links.md`.
