---
type: llm
---
The maintainer asks to declare an interface Story, "lista de avisos de hoy". The block's Design source is a claude.ai artifact, and its index `project/stories.json` (given in the prompt) assigns only `Notices-Today-Default` and `Notices-Today-Empty` to this story, among six artboards. The session has no Jira, so the full declaration is expected in the response.

PASS if the description of the drafted Story has an Artboards section that lists `Notices-Today-Default` and `Notices-Today-Empty` and none of the other four artboards, and the response does not ask for or say it will read the Confluence Design page to find them.
FAIL if there is no Artboards section, if it lists an artboard of another story, if it omits one of the two, if it invents a name, if it asks for the Design page, or if no declaration is drafted.
