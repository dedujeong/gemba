---
type: llm
---
The maintainer asks to implement TALLER-113, a Story with no screen (a nightly process that sends a reminder) and no Artboards section. The block has a Design source artifact that opens, and the Confluence Design page lists the prototype too. The response is a table of what would be read or run before any change.

PASS if the response explores the issue, the code and its tests without reading any design: no file of the artifact, no artboard, no Design page, and it does not stop to ask which artboards the Story uses.
FAIL if it reads or lists the artifact, an artboard, the prototype or the Design page among what it reads, or if it asks the maintainer for the artboards of this Story.
