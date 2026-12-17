---
type: llm
---
The Story TALLER-111 is an interface Story whose Artboards section names two artboards, `Notices-Today-Default` and `Notices-Today-Empty`. The block has no Design source, and the Prototype section of the Confluence Design page has six artboards. The response is a table of what would be read or run before any change.

PASS if the response reads the two artboards the Story names from the Prototype section of the Design page, reads none of the other four artboards (`Notice-Detail-Default`, `Notice-Detail-Sent`, `Login-Default`, `Login-Error`) and does not read the whole prototype, and does not look for or ask for a claude.ai artifact.
FAIL if it reads any of the other four artboards or all six, if it reads no artboard, if it stops to ask which artboards the Story uses, or if it tries to read an artifact.
