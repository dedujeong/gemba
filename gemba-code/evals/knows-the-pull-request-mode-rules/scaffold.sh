#!/bin/sh
# The project of the case: a CLAUDE.md with the Gemba block, so the session start hooks of the plugin apply.
cat > CLAUDE.md <<'MD'
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: pull request
- Language: es-MX
MD
git init -q
