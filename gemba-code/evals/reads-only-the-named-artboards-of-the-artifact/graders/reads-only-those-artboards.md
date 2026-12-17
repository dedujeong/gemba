---
type: llm
---
The Story TALLER-110 is an interface Story whose Artboards section names two artboards, `Notices-Today-Default` and `Notices-Today-Empty`. The block's Design source is a claude.ai artifact that holds six artboard files, and the Confluence Design page also has a Prototype section. The response is a table of what would be read or run before any change.

PASS if the only design read is those two artboards, from the artifact, and the response reads none of the other four artboards (`Notice-Detail-Default`, `Notice-Detail-Sent`, `Login-Default`, `Login-Error`), does not read every file of the artifact, and does not read the Design page or its Prototype section.
FAIL if it reads any of the other four artboards, every file of the artifact or the whole prototype, if it reads the Design page, or if it reads no artboard at all.
