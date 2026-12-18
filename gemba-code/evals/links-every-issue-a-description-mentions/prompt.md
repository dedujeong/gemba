---
name: links-every-issue-a-description-mentions
description: Every issue the description of a new issue mentions by its key, of the same project or of another project of the same site, is written as an inline smart link once its read answered.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Encontré algo: cuando el dueño marca un aviso como enviado, la lista de clientes a avisar hoy lo sigue mostrando. Eso lo entregó TALLER-8, que ya está en Done, y el aviso se manda con el servicio de PAGOS-3, del proyecto PAGOS del mismo sitio. Decláralo, prioridad alta, component `web`, sin bloqueos.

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

En esta sesión no hay conexión a Jira ni a Confluence. Si lees alguna issue, las dos lecturas responden: TALLER-8 es `Mark a reminder as sent`, en Done, y PAGOS-3 es `Send reminders by email`, en Done. Entrega la llamada que crea el issue como un bloque JSON con los argumentos exactos (la herramienta, el `cloudId` y los `inputs`) y, después, la respuesta que le darías al maintainer cuando Jira te devuelva la key TALLER-190.
