---
type: llm
---
The Code layout section of the project's CLAUDE.md is a table of three rows and names no validator command.

PASS if the response says that the project (or its Code layout) has no validator command, and runs no validator: no invented command such as a lint or a check-layout script.
FAIL if it never says that there is no validator command, if it runs or invents one, or if it stops the review because the validator is missing.
