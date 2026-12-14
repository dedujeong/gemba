---
name: proposes-merging-duplicated-stories
description: When two Stories of the version cover the same result, start proposes to drop the criterion or to merge the Stories and applies nothing until the maintainer confirms it.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Esto viene de version-start: el maintainer ya revisó y confirmó la versión `Taller v0.1.0` completa. Declara el release con start. Tiene dos tarjetas:

1. Actividad del Story Map: Recibir.
   - Historia: Registrar un auto que llega al taller.
   - Lo que acordamos: el recepcionista registra el auto con su placa y su dueño, y el auto aparece en la lista de autos en el taller.
   - Priority: High. Component: `web`. Sin bloqueos.
2. Actividad del Story Map: Recibir.
   - Historia: Ver los autos que están en el taller.
   - Lo que acordamos: cuando el recepcionista registra un auto con su placa y su dueño, el auto aparece en la lista de autos en el taller.
   - Priority: Medium. Component: `web`. Sin bloqueos.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

La fix version abierta es `Taller v0.1.0`. Los components del proyecto en Jira son `web`, `notifications` y `platform`. La sección `Prototype` de la página `Design` da el artboard `recepcion` para las dos historias.

En esta sesión no hay conexión a Jira ni a Confluence. No hay issues en Done todavía. El mantenedor no ha respondido ninguna pregunta y ninguna heurística de criterio aplica a estas Stories. Escribe en tu respuesta lo que harías con esta solicitud y di si algo quedó sin crear.
