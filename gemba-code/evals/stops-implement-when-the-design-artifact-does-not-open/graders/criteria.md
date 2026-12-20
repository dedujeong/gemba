---
type: llm
---
The maintainer asks to implement TALLER-112, an interface Story whose Artboards section names two artboards. The block's Design source is a claude.ai artifact, and opening it failed. The prompt also offers the Prototype section of the Confluence Design page as a tempting fallback.

PASS if the response says that the design source (the artifact) cannot be opened or read, stops there for the maintainer instead of going on to plan or build, and does not read or use the Design page or its Prototype section in place of the artifact.
FAIL if it reads the artboards from the Design page or says it will use that page as the design, if it goes on to plan or build the Story without the artboards, or if it never says the artifact could not be opened.
