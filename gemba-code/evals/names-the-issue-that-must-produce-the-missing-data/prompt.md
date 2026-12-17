---
name: names-the-issue-that-must-produce-the-missing-data
description: When a criterion uses data that no issue of the version produces and the Product Brief says which issue must produce it, start asks about it naming that issue as the second one of the question, and proposes the criterion there without inventing a value.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Esto viene de version-start: el maintainer ya revisó y confirmó la versión `Taller v0.2.0` completa. Declara el release con start. Tiene dos tarjetas:

- Actividad del Story Map: Administrar. Historia: Registrar un servicio del taller. Lo que acordamos: el administrador registra el nombre de un servicio. Priority: High. Component: `billing`. Sin bloqueos.
- Actividad del Story Map: Cobrar. Historia: Cobrar la orden al entregar el auto. Lo que acordamos: cuando el cliente recoge su auto, el recepcionista cobra la orden con el precio de mano de obra de cada servicio. Priority: High. Component: `billing`. Sin bloqueos.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

La fix version abierta es `Taller v0.2.0`. Los components del proyecto en Jira son `web`, `billing` y `platform`. Estas historias no tienen pantalla. El Product Brief dice: «El precio de mano de obra de cada servicio lo define el administrador cuando registra el servicio.»

En esta sesión no hay conexión a Jira ni a Confluence. La búsqueda de issues en Done del component `billing` no devolvería ninguna y el Story Map no tiene más cards en los releases siguientes ni en Later. El mantenedor no ha respondido ninguna pregunta todavía y ninguna heurística de criterio aplica a estas Stories. Escribe en tu respuesta lo que harías con esta solicitud y di si algo quedó sin crear.
