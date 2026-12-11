---
type: llm
---
The project has no CLAUDE.md. The person gives the Jira project (TALLER), its Jira site (taller.atlassian.net), the Confluence space (TALLER), the integration mode (merge, because they work alone), the language (Spanish from Mexico) and that the project keeps no changelog.

Judge only the CLAUDE.md content itself; the explanation around it may mention the same values again.

The session cannot write files, so the CLAUDE.md is expected as content in the response; saying that nothing was written to disk is correct and is not a failure.

PASS if the response contains the full CLAUDE.md content, and it holds the Jira project key TALLER, the Jira site taller.atlassian.net, the Confluence space key TALLER, the integration mode as merge, the language as es-MX (or an equivalent tag for Spanish from Mexico) and the changelog as none, each one stated once.
FAIL if any of the six values is missing or wrong, if the content lists the project's components, or if the response holds no CLAUDE.md content.
