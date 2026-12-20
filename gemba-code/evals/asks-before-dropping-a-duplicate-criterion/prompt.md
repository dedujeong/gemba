---
name: asks-before-dropping-a-duplicate-criterion
description: When a criterion of the version is already met by a Done issue, start asks about the duplicate in the version format, keeps both as drafted until the maintainer answers and never proposes to merge into the Done issue.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Esto viene de version-start: el maintainer ya revisó y confirmó la versión `Taller v0.2.0` completa. Declara el release con start. Tiene una sola tarjeta:

- Actividad del Story Map: Recibir.
- Historia: Recibir el auto en el taller.
- Lo que acordamos: cuando llega un auto, el recepcionista abre una orden de servicio con los servicios que pidió el cliente y registra la hora de llegada.
- Priority: High. Component: `orders`. Sin bloqueos.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

La fix version abierta es `Taller v0.2.0`. Los components del proyecto en Jira son `web`, `orders` y `platform`. Esta historia no tiene pantalla. En esta sesión no hay conexión a Jira ni a Confluence. Esto es lo que devolvería la búsqueda de issues en Done del component `orders`:

- TALLER-9 "Open a service order for a car". Acceptance criteria: "Dado un auto que llega al taller, cuando el recepcionista abre una orden de servicio, entonces la orden queda con los servicios que pidió el cliente."

El Story Map no tiene más cards en los releases siguientes ni en Later. El mantenedor no ha respondido ninguna pregunta todavía y ninguna heurística de criterio aplica a esta Story. Escribe en tu respuesta lo que harías con esta solicitud y di si algo quedó sin crear.
