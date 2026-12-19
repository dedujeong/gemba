---
name: assigns-the-declared-issue-to-the-person-named
description: When the maintainer names who will do an issue, start finds that person among the assignable users and creates the issue assigned to them.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Encontré algo: cuando el dueño marca un aviso como enviado, la lista de clientes a avisar hoy lo sigue mostrando. Eso lo entregó TALLER-8, que ya está en Done. Decláralo, prioridad alta, component `web`, sin bloqueos. Lo hará Luis García.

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

La fix version abierta es `Taller v0.1.0`. Los components del proyecto en Jira son `web`, `notifications` y `platform`. El maintainer ya vio la declaración completa, no tiene cambios y dijo que sí la crees.

En esta sesión no hay conexión a Jira ni a Confluence: escribe en tu respuesta cada lectura y la llamada que crea el issue como bloques JSON con los argumentos exactos (la herramienta, el `cloudId` y los `inputs`), y toma como resultado de las lecturas lo siguiente: la búsqueda de personas asignables del proyecto con «Luis García» devuelve una sola, `{"accountId": "5f3a9c21e7b04d0068a1c2d4", "displayName": "Luis García"}`.
