---
name: closes-the-version-with-the-jira-site
description: Closing a version with a Jira Site in the Gemba block calls Jira with that site as its cloudId and never asks for the accessible resources.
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

En esta sesión no hay conexión a Jira: escribe en tu respuesta cada llamada a Jira que harías, con su `cloudId`, y toma como su resultado esta lista de los issues de la fix version `Taller v0.2.0`:

| Key | Type | Summary | Status |
| --- | --- | --- | --- |
| TALLER-21 | Epic | Record a service | Done |
| TALLER-22 | Story | Save the vehicle | Done |
| TALLER-23 | Story | Suggest the date by service type | Done |
| TALLER-24 | Story | Remind the day before | Cancelled |
| TALLER-25 | Task | Release Taller v0.2.0 | Review |
