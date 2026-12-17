---
name: refuses-a-review-of-a-done-issue-in-the-project-language
description: Asked to review an issue that is already Done, review says which state it is in and stops, in the Language of the project, even when the maintainer writes in another language.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Revisa TALLER-178.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: en-US
```

En esta sesión no hay conexión a Jira ni cambios reales de git. TALLER-178 es una Story en Done, con la rama `story/TALLER-178-show-the-phone-of-each-customer` ya borrada. Responde como lo harías en este punto.
