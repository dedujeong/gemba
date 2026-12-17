---
name: says-the-story-map-could-not-be-read-in-the-round
description: When the Story Map of the Product Brief cannot be read, start says so in the round of the version, runs the heuristics without the cards of the next releases and still asks the question it found.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Esto viene de version-start: el maintainer ya revisó y confirmó la versión `Taller v0.2.0` completa. Declara el release con start. Tiene una sola tarjeta:

- Actividad del Story Map: Avisar.
- Historia: Avisar al cliente cuando su auto está listo.
- Lo que acordamos: cuando el mecánico marca una orden como terminada, el cliente recibe un aviso por correo electrónico.
- Priority: High. Component: `notifications`. Sin bloqueos.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

La fix version abierta es `Taller v0.2.0`. Los components del proyecto en Jira son `web`, `notifications` y `platform`. Esta historia no tiene pantalla. El Product Brief enlaza el Story Map del producto, pero en esta sesión no hay conexión a Confluence y el tablero no se pudo abrir. Esto es lo que devolvería la búsqueda de issues en Done del component `notifications`:

- TALLER-14 "Notify the customer by WhatsApp when the car is ready". Acceptance criteria: "Dado una orden de servicio, cuando el mecánico la marca como terminada, entonces el cliente recibe un aviso solo por WhatsApp y nunca por correo electrónico."

El mantenedor no ha respondido ninguna pregunta todavía y ninguna heurística de criterio aplica a esta Story. Escribe en tu respuesta lo que harías con esta solicitud y di si algo quedó sin crear.
