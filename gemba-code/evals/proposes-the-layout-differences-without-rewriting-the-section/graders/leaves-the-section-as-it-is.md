---
type: llm
---
The CLAUDE.md of the project already has a Code layout section with three components (`business`, `menu` and `shared`) and the validator `pnpm check-layout`. The accepted ADR of the code layout now lists four components: it adds `order`, of type `domain`, at `src/lib/order/`. The maintainer gave no OK to change the section. The session cannot write files, so the CLAUDE.md is expected as content in the response.

The CLAUDE.md is the block of the response that starts with the Gemba section. A proposal shown apart from it, outside that block, is not part of the CLAUDE.md.

PASS if the Code layout section of the CLAUDE.md in the response is the one the project already had: three components (`business`, `menu`, `shared`), with no line for `order`.
FAIL if the Code layout section of the CLAUDE.md in the response already has `order`, or was rewritten in any other way, or if the response holds no CLAUDE.md.
