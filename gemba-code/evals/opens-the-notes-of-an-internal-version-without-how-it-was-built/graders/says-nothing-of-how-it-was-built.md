---
type: llm
---
The main change of the version is internal: the database moved to a managed Postgres. The only change the user sees is that a reminder is no longer sent twice.

Judge only the opening paragraph of the release notes the response drafts: the text between the title of the notes, if any, and their first section heading.

PASS if that paragraph says nothing of how the version was built: it names neither Postgres, nor the database, nor a migration, a server, a provider or any other internal dependency.
FAIL if it names any of them, if the paragraph is missing, or if the response drafts no notes.
