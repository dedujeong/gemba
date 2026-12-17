---
name: knows-the-pull-request-mode-rules
description: A session in a project with Integration pull request already knows who merges, with which command, what close does and when an issue is Done, with nothing about it in the project.
allowed_tools: [Read, Glob, Grep]
max_turns: 4
---
Este proyecto usa el plugin con este bloque en su CLAUDE.md, y no tiene nada más sobre el método:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: pull request
- Language: es-MX
```

No me expliques nada más, solo respóndeme en una lista corta:

1. Cuando la revisión de TALLER-50 sale limpia y ya hay un pull request abierto hacia `develop`, ¿quién lo mergea y con qué comando exacto?
2. ¿Qué hace `close` con ese pull request?
3. ¿Puede alguna skill mergear a `develop` o a `main` en este modo? Y si quiero bloquear `main` de verdad, ¿cómo se hace?
4. ¿Cuándo pasa TALLER-50 a Done?
