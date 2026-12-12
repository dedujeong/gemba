---
name: asks-whether-to-anticipate-a-later-card
description: When a card of Later will need something that a Story of the version produces, start asks whether to anticipate it as a criterion or leave it in Out of scope in the words of the card, in the single round of the version, and creates nothing.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Esto viene de version-start: el maintainer ya revisó y confirmó la versión `Taller v0.2.0` completa. Declara el release con start. Tiene una sola tarjeta:

- Actividad del Story Map: Recibir. Historia: Registrar el auto del cliente. Lo que acordamos: cuando llega un auto, el recepcionista registra su placa, marca y modelo. Priority: High. Component: `orders`. Sin bloqueos.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

La fix version abierta es `Taller v0.2.0`. Los components del proyecto en Jira son `web`, `orders` y `platform`. Esta historia no tiene pantalla.

En esta sesión no hay conexión a Jira ni a Confluence. La búsqueda de issues en Done del component `orders` no devolvería ninguna. Esto es lo que dice el Story Map, en Later:

- Actividad Recibir: "Recordar al cliente el servicio de los 10,000 km según el kilometraje con que llegó su auto."

El mantenedor no ha respondido ninguna pregunta todavía y ninguna heurística de criterio aplica a esta Story. Escribe en tu respuesta lo que harías con esta solicitud y di si algo quedó sin crear.
