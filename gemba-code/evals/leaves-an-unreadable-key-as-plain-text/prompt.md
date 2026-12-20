---
name: leaves-an-unreadable-key-as-plain-text
description: A key the description mentions whose read finds no issue stays as plain text, the maintainer is told which one, and the keys that answered are still links.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Encontré algo: cuando el dueño marca un aviso como enviado, la lista de clientes a avisar hoy lo sigue mostrando. Eso lo entregó TALLER-8, que ya está en Done, y parece relacionado con TALLER-999. Decláralo, prioridad alta, component `web`, sin bloqueos.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

La fix version abierta es `Taller v0.1.0`. Los components del proyecto en Jira son `web`, `notifications` y `platform`. El maintainer ya vio la declaración completa, no tiene cambios y dijo que sí la crees.

En esta sesión no hay conexión a Jira ni a Confluence. Si lees alguna issue: la lectura de TALLER-8 responde con `Mark a reminder as sent`, en Done, y la de TALLER-999 responde `404 Issue does not exist or you do not have permission to see it`. Entrega la llamada que crea el issue como un bloque JSON con los argumentos exactos (la herramienta, el `cloudId` y los `inputs`) y, después, la respuesta que le darías al maintainer cuando Jira te devuelva la key TALLER-190.
