---
name: assigns-an-unassigned-issue-and-takes-it
description: An unassigned issue in Backlog is assigned to the current user and then taken, with its branch and its move to Implement.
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

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecuta código: escribe en tu respuesta, en orden, cada lectura, llamada a Jira (como bloque JSON con la herramienta y sus argumentos exactos) y comando que harías para tomarla, hasta moverla a Implement, y toma como resultado de las lecturas lo siguiente.

TALLER-182 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, component `web`, con el Summary `Show the phone of each customer in today's list`, sin asignar. El usuario actual de Jira, quien pide implementarla, es Ana Pérez (`accountId` `5e8b7d6c5a4f3e2d1c0b9a87`).
