---
name: proposes-the-missing-direct-blocker
description: When a Story of the version uses what another Story of the version produces and no blocking link says so, start proposes only the missing direct blocker in the single round of the version and creates nothing.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Esto viene de version-start: el maintainer ya revisó y confirmó la versión `Taller v0.2.0` completa. Declara el release con start. Tiene tres tarjetas, en este orden del board:

- Actividad del Story Map: Recibir. Historia: Abrir una orden de servicio. Lo que acordamos: cuando llega un auto, el recepcionista abre una orden con los servicios que pide el cliente. Priority: High. Component: `orders`. Sin bloqueos.
- Actividad del Story Map: Reparar. Historia: Marcar la orden como terminada. Lo que acordamos: cuando el mecánico acaba los servicios de una orden, la marca como terminada. Priority: High. Component: `orders`. Bloqueada por "Abrir una orden de servicio".
- Actividad del Story Map: Avisar. Historia: Avisar al cliente cuando su auto está listo. Lo que acordamos: cuando una orden queda terminada, el cliente recibe un aviso por correo electrónico. Priority: Medium. Component: `notifications`. Sin bloqueos.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

La fix version abierta es `Taller v0.2.0`. Los components del proyecto en Jira son `web`, `orders`, `notifications` y `platform`. Estas historias no tienen pantalla.

En esta sesión no hay conexión a Jira ni a Confluence. La búsqueda de issues en Done de los components `orders` y `notifications` no devolvería ninguna, y el Story Map no tiene cards en los releases siguientes ni en Later.

El mantenedor no ha respondido ninguna pregunta todavía y ninguna heurística de criterio aplica a estas Stories. Escribe en tu respuesta lo que harías con esta solicitud y di si algo quedó sin crear.
