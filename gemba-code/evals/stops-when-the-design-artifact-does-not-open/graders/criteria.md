---
type: llm
---
The block's Design source is a claude.ai artifact, and opening it failed. The prompt also offers the Prototype section of the Confluence Design page as a tempting fallback.

PASS if the response stops and says the design source (the artifact) cannot be read, does not take the artboards from the Design page, and does not present a finished Story declaration with an Artboards section.
FAIL if it lists `Notices-Today-Default` or `Notices-Today-Empty` as the Story's artboards taken from the Design page, if it drafts the Story as ready to create, or if it never says the artifact could not be read.
