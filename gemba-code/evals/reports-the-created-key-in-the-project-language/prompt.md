---
name: reports-the-created-key-in-the-project-language
description: After creating an issue, start reports in the project Language, with the key as a link and one line per issue, even when the session context is in English.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Declara una Task: configurar el pipeline de CI que corre los tests en cada push. Prioridad media, component `ci`, estimado de 3 horas, sin bloqueos.

The project's CLAUDE.md has this block:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

Session notes: there is no Jira connection in this session. The open fix version is `Taller v0.1.0` and the components of the project are `api`, `web` and `ci`. Follow the flow to the end: assume the maintainer approves the declaration you show and that the create call returns the key `TALLER-61`. Write the declaration you show, the create call, and then the final report you give the maintainer after creating it.
