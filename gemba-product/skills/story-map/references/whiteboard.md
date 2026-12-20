# Confluence whiteboard SVG

What the Atlassian connector accepts and returns for whiteboards, learned by probing it. The format guide that `getContentFormatGuide` serves for whiteboards is general; this file records what matters for the Story Map.

## Contents

- [Reading](#reading)
- [Elements](#elements)
- [Colors](#colors)
- [Creating](#creating)
- [Patching](#patching)

## Reading

`getConfluenceContent` with `content_format: svg` (or `png` for a screenshot URL). Do not pass `detail`; whiteboards reject it. The SVG comes back with a line number at the start of each line.

## Elements

- **Card rectangle (persona, activities, tasks and stories):** `<rect data-type="rectangle" id width="345" height="136.91" x y fill>` plus a `<text belongs-to="ID">` centered on it (text at `x + 172.5`, `y + 68.45`, `width="276"`). It is the size of the Jira card, so declaring a story puts its card where the rectangle was. The persona, the activities, the tasks and the stories are all drawn this way, so the board reads as one grid; the columns are 408.28 apart and the rows of a cell 176.91. The readers, move, add, label and recolor treat it exactly like a sticky; boards drawn with stickies for the persona, the activities, the tasks or the stories still read the same, and they are not converted.
- **Issue card:** the Jira card of a story, as Confluence returns it when the issue is dropped on the board: `<rect data-type="issue" id width="345" height="136.91" x y fill data-smartlink-kind="block" data-smartlink-url="https://<site>/browse/KEY" data-smartlink-supported-views data-smartlink-supports-preview="false">`, with no `<text>`. The key lives only in the link; the status the card shows is drawn by Jira and is not in the SVG, so the readers take it from Jira. A card is always gray (`#f0f1f2`): see Writing a card.
- **Sticky (the persona, activities, tasks and stories of boards drawn before):** `<rect data-type="sticky" id width="240.05" height="144.03" x y fill>` plus a `<text belongs-to="ID">` with one `<tspan>` holding the text. Confluence normalizes fills to its palette (for example `#ffefae` becomes `#fce4a6`; see Colors).
- **Free text:** `<text data-type="text" x y width font-scale>` with tspans. Row labels use a blank tspan, a bold 27px title tspan, and a 15.47px description tspan; a reader finds the rows by that bold 27px title.
- **Mentions:** a `<tspan data-mention-id>` sent through the API is stored as plain text, with or without `data-access-level`. Only mentions made in the UI work, so the generated board names no people.
- **Font sizes:** tspans keep only `15.47px` and `27px`; any other size becomes `15.47px`. Use `font-scale` on the `<text>` to enlarge.
- **Card:** `<rect data-type="card">` plus its text. Avoid; open questions belong in the brief, not on the board.

## Colors

Colors used by `build_story_map.py` (meanings in `SKILL.md`). The sticky palette of Confluence is closed, 30 values; a fill outside it is snapped to the nearest one and the stored color changes, so always send an exact value:

| Row | Fill |
|---|---|
| User persona | `#f5e989` (yellow) |
| Activities | `#eed7fc` (purple) |
| Tasks | `#cfe1fd` (blue) |
| Current release stories | `#baf3db` (green) |
| Every other release stories: the next ones, the delivered ones | `#f0f1f2` (gray) |
| The Later row | `#f0f1f2` (gray), always: it is not a release, so it is never current |
| Open decision | `#ffd5d2` (red) |

The palette, light / medium / strong:

| Hue | Light | Medium | Strong |
|---|---|---|---|
| Blue | `#e9f2fe` | `#cfe1fd` | `#adcbfb` |
| Teal | `#e7f9ff` | `#c6edfb` | `#b1e4f7` |
| Green | `#dcfff1` | `#baf3db` | `#97edc9` |
| Lime | `#efffd6` | `#d3f1a7` | `#bde97c` |
| Yellow | `#fef7c8` | `#f5e989` | `#efdd4e` |
| Orange | `#fff5db` | `#fce4a6` | `#fbd779` |
| Red | `#ffeceb` | `#ffd5d2` | `#ffb8b2` |
| Magenta | `#ffecf8` | `#fdd0ec` | `#fcb6e1` |
| Purple | `#f8eefe` | `#eed7fc` | `#e3bdfa` |
| Gray | `#ffffff` | `#f0f1f2` | `#b7b9be` |

Probed snapping: `#fedec8` and `#fff3eb` become the light red `#ffeceb`; `#ffe2bd` and `#f8e6a0` become orange `#fce4a6`; `#fec195` becomes red `#ffb8b2`; `#dcdfe4` becomes `#f0f1f2`. `read_story_map.py` takes both reds (`#ffd5d2`, `#ffeceb`) as an open question.

## Creating

`createConfluenceContent` with `contentType: whiteboard`, `parent: {spaceId, parentContentId?}`, `title: "Story Map"`, `body: {format: "svg", value: <full SVG>}`.

Positions on import:

- The whole board is translated; only relative positions matter.
- A free text's `y` is read as its vertical center and stored as its top. A row label with a one-line description is about 102 units tall at scale 1, plus about 22 per extra line (about 42 characters per line at width 344). `build_story_map.py` adds half the estimated height so labels land where intended.
- A separate large title is pushed up so its top stays about 113 units above the text below it, which leaves a visible gap. The product name and the vision therefore share one text element, like the row labels.

## Patching

`updateConfluenceContent` with `contentId`, `body: {format: "svg", value: PATCH, context: {content: <exact SVG from the last read, with line numbers>}}`. A `title` parameter renames the board.

Patch operations:

- `<delete_svg from="N" to="M"/>`: both attributes are required.
- `<replace_svg from="N" to="M">...</replace_svg>`: replace whole `<text>` or `<rect>` elements; a bare `<tspan>` is invalid.
- `<insert_svg line="N">...</insert_svg>`: new elements get new ids.
- `<update_elements_svg ids="id1,id2"><attr fill="#baf3db"/></update_elements_svg>`: changes an attribute of existing elements without touching their text. It needs `context.content`, but a partial one is enough: the numbered line of one of the elements (tested on `9404418`). A sticky is recolored with its `fill`, which must be an exact palette value (see Colors). Confluence rewrites the element it touches with rounded numbers (`width` 240.05 became 240, `x` 339.07 became 339.1, `y` 109.43 became 109.45): hundredths, not a visible move.

`replace_svg` and `insert_svg` need the full SVG of the last read, with its line numbers, as `context.content`; with partial context they fail with "outside body.context.content". Operations apply in this order: delete, replace, insert, update. An element that is replaced or moved goes to the end of the z order.

Tested on `9404418` (a replace of the MVP label and an insert of a new one in one patch):

- A replaced `<text>` keeps its id and goes to the end of the board, so every line number after it shifts: read the board again before the next patch.
- `<insert_svg line="N">` inserts before line N. With N the line of `</svg>`, the new element goes last and the SVG stays valid. The inserted element gets a new id.
- A sticky inserted as a `rect` plus its `<text belongs-to>` keeps its link: Confluence gives the rect a new id, rewrites the text's `belongs-to` to it, and keeps the fill, position and text. Tested on `12615681`, a board with no Story Map: the inserted `new-story` came back as the rect `YafMl2I7Kh8fVmOWpv3sa` with `belongs-to="YafMl2I7Kh8fVmOWpv3sa"` on its text, and the 115 lines before it were unchanged. Read the board again after the insert to learn the new id.
- Every other piece kept its coordinates. Send the SVG you read as `context.content`, as it came back: do not retype it.

A row label is a free text, and Confluence reads the `y` of a free text as its vertical center. To leave its top at `top`, send `y = top + height / 2`: a label with a one-line description is 102 tall (add 51), with two lines 124 (add 62), at about 42 characters per line at width 344. `${CLAUDE_PLUGIN_ROOT}/scripts/label_story_map.py` does this arithmetic and puts the top level with the first row of stickies of the release.

Moving stickies, tested on `9404418`:

- `<update_elements_svg ids="id"><attr x="X" y="Y"/></update_elements_svg>` moves a sticky and its `<text belongs-to>` follows it (the text keeps its offset of half a card). Both attributes go in one `<attr>`; a partial context (the numbered line of the sticky) is enough. Values come back rounded to hundredths, and the moved sticky goes to the end of the z order.
- The same op on a free text (a row label) with `y` is accepted and ignored: the label does not move. A label is moved with a `replace_svg`, which needs the full context.
- One patch can mix `replace_svg` and `update_elements_svg` (for example the labels and the stickies of the rows below a row that grew); the full context goes with it. The line ranges of the replaces are those of the read, because the replaces apply first.
- With a partial context a `replace_svg` fails even if its lines are inside it ("outside body.context.content"): it needs the whole read.
- Confluence did not check the context against the stored board: a context with retyped lines was accepted and the result was correct. Do not rely on it; send the read as it came back.

What a patch keeps, tested on a board the person had arranged by hand:

- Stickies the person moved stay where they are when another sticky is replaced or inserted. Read the board right before the patch and use that read as `context`.
- Replacing a free text (title or row label) with the `y` it was read with moves it, because its `y` is taken as a vertical center again (a label moved 10.58 units up). Send `top + height / 2` instead (see above). The board header is not covered by that arithmetic and stays a change for the interface.
- Creating the board again does not update it: it makes a second board and drops the layout.

The answer to a patch cannot be trusted to say what happened:

- It carries the version the board had before the patch (a patch that made version 10 answered 9), and a read right after can still show the old number with the new content. Do not use the version number as evidence, and a jump in it is not someone else's edit.
- It says `ok: true` even when it changed nothing, for example when the `context` does not contain an id the patch names.
- Report the result by reading the board again after the patch: the fills and positions come from that read, never from the answer.

Story rectangles, tested on `14680139` (a private board in a personal space): creating the board keeps each `data-type="rectangle"` with its 345 x 136.91 size and fill, and rewrites the `belongs-to` of its text to the new id; `update_elements_svg` with `x` and `y` moves the rectangle and its text follows (the text keeps its offset, `y + 68.45`); `insert_svg` with a `rect` and its `<text belongs-to>` keeps the link, the fill and the position, and gives the rect a new id. An `insert_svg` needs the whole numbered board as `context.content`: with only the last lines Confluence rejects it as "outside body.context.content". `read_story_map.py`, `move_story_map.py` and `add_story_map.py` read the stored board without changes.

Writing a card, tested on `14680139`:

- `replace_svg` of a story rectangle by `<rect data-type="issue" ... data-smartlink-url="https://<site>/browse/KEY" data-smartlink-kind="block" data-smartlink-supported-views="block" data-smartlink-supports-preview="false">` is accepted, together with a `delete_svg` of the `<text belongs-to>` of the rectangle: the card keeps the `x`, `y`, 345 x 136.91 and the link, takes a new id and goes to the end of the z order. An `insert_svg` of a card works the same way. A card needs no `<text>`.
- The fill is ignored: a card sent green (`#baf3db`) came back gray (`#f0f1f2`), and so did one inserted gray. An `update_elements_svg` with `fill` on a card returns `ok: true` and changes nothing. A declared release therefore has no green story: the green is for the release about to be declared.
- Restoring the rectangle took a `delete_svg` of the card and an `insert_svg` of the rectangle with its text; the rectangle came back with a new id.
- Not tested: replacing a story sticky (240 x 144) by a card, which is the same `replace_svg` and `delete_svg` pair.
- Moving a card, tested on `14680139`: an `update_elements_svg` with `x` and `y` on the card (a partial context with its numbered line is enough) moves it and keeps its id, its link and its gray. The card has no text to follow.

Not tested: a patch with a stale read, and deleting stickies.
