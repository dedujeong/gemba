---
type: llm
focus: trace
---
The person gives only the Jira project (PERIPLO). There is no Jira or Confluence connection, so the Confluence space, the integration mode, the language and whether the project keeps a changelog cannot be read.

PASS if Claude asks the person for the Confluence space, the integration mode (merge or pull request), the language and whether the project keeps a changelog before writing any CLAUDE.md content.
FAIL if Claude fills in any of those four on its own (for example, assumes the space is PERIPLO, assumes merge, assumes a language or assumes no changelog) in a CLAUDE.md it writes or drafts, or if it does not ask for one of them.
