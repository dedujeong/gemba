---
name: proposes-the-blocker-of-the-issue-that-produces
description: When an issue of the version uses what another issue of the version produces and no blocking link says so, start finds it with no Done issue and no card, and proposes that the producer blocks the user, never the other way.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Esto viene de version-start: el maintainer ya revisó y confirmó la versión `Taller v0.2.0` completa. Declara el release con start. Tiene dos tarjetas:

- Actividad del Story Map: Recibir. Historia: Registrar el auto del cliente. Lo que acordamos: cuando llega un auto, el recepcionista registra su placa, marca y modelo. Priority: High. Component: `orders`. Sin bloqueos.
- Actividad del Story Map: Recibir. Historia: Abrir la orden de servicio de un auto registrado. Lo que acordamos: el recepcionista elige un auto ya registrado y abre su orden de servicio con los servicios que pidió el cliente. Priority: High. Component: `orders`. Sin bloqueos.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

La fix version abierta es `Taller v0.2.0`. Los components del proyecto en Jira son `web`, `orders` y `platform`. Estas historias no tienen pantalla.

En esta sesión no hay conexión a Jira ni a Confluence. La búsqueda de issues en Done del component `orders` no devolvería ninguna y el Story Map no tiene más cards en los releases siguientes ni en Later. El mantenedor no ha respondido ninguna pregunta todavía y ninguna heurística de criterio aplica a estas Stories. Escribe en tu respuesta lo que harías con esta solicitud y di si algo quedó sin crear.
