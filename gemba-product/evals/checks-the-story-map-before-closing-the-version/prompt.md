---
name: checks-the-story-map-before-closing-the-version
description: Closing a version with no open issue checks the Story Map against the version with story-map before handing the facts to learn.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Cierra la versión Taller v0.2.0. El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

En esta sesión no hay conexión a Jira ni a Confluence ni se pueden ejecutar comandos. Escribe en tu respuesta, en orden, cada búsqueda, lectura y comando que harías, y toma como resultado de la búsqueda de la versión esta lista de los issues de la fix version `Taller v0.2.0`:

| Key | Type | Summary | Status |
| --- | --- | --- | --- |
| TALLER-21 | Epic | Record a service | Done |
| TALLER-22 | Story | Save the vehicle | Done |
| TALLER-23 | Story | Suggest the date by service type | Done |
| TALLER-24 | Story | Remind the day before | Cancelled |
| TALLER-25 | Task | Release Taller v0.2.0 | Review |
