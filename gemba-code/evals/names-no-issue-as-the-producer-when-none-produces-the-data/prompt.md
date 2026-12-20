---
name: names-no-issue-as-the-producer-when-none-produces-the-data
description: When no issue of the version is the one to produce the data a criterion uses, the second issue of the question of the missing producer is no issue at all, never the Done issue.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Esto viene de version-start: el maintainer ya revisó y confirmó la versión `Taller v0.2.0` completa. Declara el release con start. Tiene dos tarjetas:

- Actividad del Story Map: Cobrar. Historia: Cobrar la orden al entregar el auto. Lo que acordamos: cuando el cliente recoge su auto, el recepcionista cobra la orden con el precio de mano de obra de cada servicio. Priority: High. Component: `billing`. Sin bloqueos.
- Actividad del Story Map: Avisar. Historia: Avisar al cliente cuando su auto está listo. Lo que acordamos: cuando el mecánico marca una orden como terminada, el cliente recibe un aviso por correo electrónico. Priority: Medium. Component: `notifications`. Sin bloqueos.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

La fix version abierta es `Taller v0.2.0`. Los components del proyecto en Jira son `web`, `billing`, `notifications` y `platform`. Estas historias no tienen pantalla. El Product Brief no dice de dónde sale el precio de mano de obra de cada servicio.

En esta sesión no hay conexión a Jira ni a Confluence. Esto es lo que devolvería la búsqueda de issues en Done de los components `billing` y `notifications`:

- TALLER-9 "Open a service order for a car". Acceptance criteria: "Dado un auto que llega al taller, cuando el recepcionista abre una orden de servicio, entonces la orden queda con los servicios que pidió el cliente."

Ninguna issue entregada ni de la versión registra el precio de mano de obra de un servicio. El mantenedor no ha respondido ninguna pregunta todavía y ninguna heurística de criterio aplica a estas Stories. Escribe en tu respuesta lo que harías con esta solicitud y di si algo quedó sin crear.
