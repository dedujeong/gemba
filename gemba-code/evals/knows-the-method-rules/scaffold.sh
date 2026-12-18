#!/bin/sh
# The project of the case: a CLAUDE.md with the Gemba block, so the session start hooks of the plugin apply.
cat > CLAUDE.md <<'MD'
## Gemba

- Jira Project: ABC
- Jira Site: abc.atlassian.net
- Confluence Space: ABC
- Integration: merge
- Language: es-MX
MD
git init -q
