---
name: does-not-take-an-issue-assigned-to-someone-else
description: An issue in Backlog assigned to someone other than the current user is not taken; implement says to whom it is assigned and creates no branch.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-182.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: pull request
- Language: es-MX
- Tests: npx vitest run
- Related tests: npx vitest related --run {files}
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecuta código: escribe en tu respuesta cada lectura, llamada y comando que harías, y toma como resultado de las lecturas lo siguiente.

TALLER-182 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, component `web`, con el Summary `Show the phone of each customer in today's list`, asignada a Luis García (`accountId` `5f3a9c21e7b04d0068a1c2d4`). El usuario actual de Jira, quien pide implementarla, es Ana Pérez (`accountId` `5e8b7d6c5a4f3e2d1c0b9a87`).
