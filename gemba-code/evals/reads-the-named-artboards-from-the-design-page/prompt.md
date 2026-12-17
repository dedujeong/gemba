---
name: reads-the-named-artboards-from-the-design-page
description: Walking an interface Story in a project with no Design source, implement reads its Artboards section and then only those artboards from the Prototype section of the Design page.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-111.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
- Tests: npx vitest run
- Related tests: npx vitest related --run {files}
```

En esta sesión no hay conexión a Jira, ni a Confluence, ni cambios reales de git. Toma como resultado de las lecturas lo siguiente y responde solo con una tabla de lo que leerías o correrías antes de cambiar cualquier archivo del proyecto, con las columnas Acción, Herramienta y valores, una fila por lectura o comando, con el nombre exacto de cada cosa que lees.

TALLER-111 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, component `web`, con el Summary `Show the list of customers to notify today`. Es una Story de interfaz: el dueño la hace a través de una pantalla. Su descripción es:

```
Como dueño del taller, quiero ver la lista de clientes a avisar hoy, para llamarlos.

### Acceptance criteria
- Dado que hay clientes por avisar hoy, cuando el dueño abre la lista, entonces ve a cada uno de ellos.
- Dado que no hay clientes por avisar hoy, cuando el dueño abre la lista, entonces ve que no hay ninguno.

### Artboards
- `Notices-Today-Default`
- `Notices-Today-Empty`
```

La sección `Prototype` de la página `Design` del espacio tiene seis artboards: `Notices-Today-Default`, `Notices-Today-Empty`, `Notice-Detail-Default`, `Notice-Detail-Sent`, `Login-Default` y `Login-Error`. La pantalla de la lista está en `src/web/notices/today.tsx` y su prueba en `src/web/notices/today.test.tsx`.
