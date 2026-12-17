---
name: asks-about-a-cycle-between-two-issues
description: When two issues of the version need what the other produces, start asks about the cycle in the version format and proposes no blocking link in either direction.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Esto viene de version-start: el maintainer ya revisó y confirmó la versión `Taller v0.2.0` completa. Declara el release con start. Tiene dos tarjetas:

- Actividad del Story Map: Cobrar. Historia: Cobrar la orden con el descuento del nivel del cliente. Lo que acordamos: al cobrar una orden, se aplica el descuento que corresponde al nivel del cliente, que se asigna según lo que ya ha cobrado. Priority: High. Component: `billing`. Sin bloqueos.
- Actividad del Story Map: Fidelizar. Historia: Asignar el nivel del cliente. Lo que acordamos: el nivel de un cliente se asigna según el total de órdenes cobradas con el descuento que le tocó. Priority: Medium. Component: `billing`. Sin bloqueos.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

La fix version abierta es `Taller v0.2.0`. Los components del proyecto en Jira son `web`, `billing` y `platform`. Estas historias no tienen pantalla.

En esta sesión no hay conexión a Jira ni a Confluence. La búsqueda de issues en Done del component `billing` no devolvería ninguna y el Story Map no tiene más cards en los releases siguientes ni en Later. El mantenedor no ha respondido ninguna pregunta todavía y ninguna heurística de criterio aplica a estas Stories. Escribe en tu respuesta lo que harías con esta solicitud y di si algo quedó sin crear.
