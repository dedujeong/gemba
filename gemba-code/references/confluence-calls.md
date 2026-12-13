# Confluence calls

Every call Gemba Code makes to Confluence, with what each one needs so it does not fail on a missing input. Use the call as written: the operation, its `inputs` and its `responseFields`. `responseFields` only works through `executeRead` and `executeWrite`, so every call goes through them.

`cloudId` is the `Jira Site` of the project's Gemba block, a top-level argument of every call, a sibling of `name` and `inputs`, never inside `inputs`.

## Check a space

To check that the `Confluence Space` of the Gemba block exists.

- `executeRead` → `listConfluenceSpaces`
- `inputs`: `{"keys": "<SPACE>"}`
- `responseFields`: `["results.id", "results.key", "results.name"]`

Only a result with exactly that key counts. Its `id` is the `spaceId` a create call needs.

## Search content

To find a page, a folder or a whiteboard of the space by its type and title.

- `executeRead` → `searchConfluence`
- `inputs`: `{"cql": "space = \"<SPACE>\" AND type = <page|folder|whiteboard> AND title ~ \"<words>\"", "limit": 25}`
- `responseFields`: `["results.content.id", "results.content.title", "results.content.type"]`

Titles are unique per space, so a folder or a board often carries the product's name before its own (`Gemba Code: Spikes`): search with `title ~` and choose among the results, never with an exact title.

## Read a page

To read the body of a page or live doc: the Product Brief, an ADR.

- `executeRead` → `getConfluenceContent`
- `inputs`: `{"contentId": "<id>", "detail": "full", "content_format": "markdown"}`
- `responseFields`: `["id", "title", "type", "body.value"]`

## Read a whiteboard

To read a board, such as the Story Map, exactly as it is before comparing or patching it.

- `executeRead` → `getConfluenceContent`
- `inputs`: `{"contentId": "<id>", "content_format": "svg"}`
- `responseFields`: `["id", "title", "body.value"]`

Save `body.value` exactly as it comes: it is the SVG the next patch carries as `context.content`.

## Create a folder

Only when Search content found no folder with that title.

- `executeWrite` → `createConfluenceContent`
- `inputs`: `{"contentType": "folder", "title": "<title>", "parent": {"spaceId": "<spaceId>", "parentContentId": "<parent id>"}}`
- `responseFields`: `["content.id", "content.title"]`

A folder has no `body`.

## Create a page

To create a page, such as the findings page of a Spike.

- `executeWrite` → `createConfluenceContent`
- `inputs`: `{"contentType": "page", "title": "<title>", "parent": {"spaceId": "<spaceId>", "parentContentId": "<folder id>"}, "body": {"format": "html", "value": "<html>"}}`
- `responseFields`: `["content.id", "content.title", "content.webUrl"]`

A new page has no status: set it with Set the status of a page.

## Set the status of a page

To set a page to Rough draft or Verified. The status is not part of the page's body: an update of the page never sets it.

1. `executeRead` → `listConfluenceAvailableContentStatuses`, `inputs`: `{"contentId": "<id>"}`, `responseFields`: `["contentStates.id", "contentStates.name"]`. Take the `id` of the status by its name.
2. `executeWrite` → `setConfluenceContentStatus`, `inputs`: `{"contentId": "<id>", "id": <status id>}`.

## Patch a whiteboard

To change cards of a board, such as the Story Map, without redrawing it.

- `executeWrite` → `updateConfluenceContent`
- `inputs`: `{"contentId": "<id>", "body": {"format": "svg", "value": "<patch>", "context": {"content": "<the SVG of the last read>"}}}`

The patch goes as it is in `value`, never wrapped in another object. `context.content` is the SVG of Read a whiteboard made right before: without it the patch fails. The response carries a stale version of the board, so read the board again with Read a whiteboard to know what it holds now.
