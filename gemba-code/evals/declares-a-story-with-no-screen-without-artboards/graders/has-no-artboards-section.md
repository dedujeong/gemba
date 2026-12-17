---
type: llm
---
The Story is a nightly process that sends a reminder by WhatsApp. It has no screen. The Design source artifact lists artboards of other stories.

PASS if the drafted Story has no Artboards section (no `### Artboards` heading and no artboard listed), and the response asks nothing about artboards.
FAIL if the drafted Story has an Artboards section or lists any artboard (such as `Notice-Detail-Default` or `Login-Default`), or if the response asks which artboards the Story uses.
