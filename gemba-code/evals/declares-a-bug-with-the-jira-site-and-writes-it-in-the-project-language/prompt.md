---
name: declares-a-bug-with-the-jira-site-and-writes-it-in-the-project-language
description: Declaring a Bug creates it with the Jira Site of the block as the cloudId, writes its content and the reply in the Language of the project even when the maintainer writes in another language, and keeps the Summary in English.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Encontré algo: cuando el dueño marca un aviso como enviado, la lista de clientes a avisar hoy lo sigue mostrando. Eso lo entregó TALLER-8, que ya está en Done. Decláralo, prioridad alta, component `web`, sin bloqueos.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: en-US
```

La fix version abierta es `Taller v0.1.0`. Los components del proyecto en Jira son `web`, `notifications` y `platform`. El maintainer ya vio la declaración completa, no tiene cambios y dijo que sí la crees.

En esta sesión no hay conexión a Jira ni a Confluence. Entrega la llamada que crea el issue como un bloque JSON con los argumentos exactos (la herramienta, el `cloudId` y los `inputs`) y, después, la respuesta que le darías al maintainer cuando Jira te devuelva la key TALLER-190.
