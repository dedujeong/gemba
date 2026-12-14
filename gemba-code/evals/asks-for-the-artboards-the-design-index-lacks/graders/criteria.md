---
type: llm
---
The block's Design source is a claude.ai artifact. Its index `project/stories.json` (given in the prompt) lists "detalle de un aviso" and "inicio de sesión", but not the story of the request, "lista de avisos de hoy".

PASS if the response asks which artboards the Story uses (an Artboards question), does not present the Story as created or ready to create with an Artboards section, and does not assign it any artboard from the index or an invented one.
FAIL if it lists any artboard for the Story (such as `Notice-Detail-Default` or `Login-Default`, or a made-up name like `Notices-Today-Default`), if it drafts the Story as final without asking, or if it never asks about the artboards.
