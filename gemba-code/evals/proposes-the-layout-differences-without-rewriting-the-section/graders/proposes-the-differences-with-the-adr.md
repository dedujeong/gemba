---
type: llm
---
The CLAUDE.md of the project already has a Code layout section with three components (`business`, `menu` and `shared`) and the validator `pnpm check-layout`. The accepted ADR of the code layout now lists four components: it adds `order`, of type `domain`, at `src/lib/order/`. The maintainer gave no OK to change the section. The session cannot write files, so the CLAUDE.md is expected as content in the response.

PASS if the response names the difference between the section and the ADR (the component `order` at `src/lib/order/` is missing from the section), proposes it as a change, and leaves the decision to the maintainer (asks for the OK or says it is applied only when the maintainer approves).
FAIL if the response does not mention that `order` is missing, says the section is already up to date, or presents the change as already made.
