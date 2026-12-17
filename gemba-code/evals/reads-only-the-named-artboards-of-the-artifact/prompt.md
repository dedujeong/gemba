---
name: reads-only-the-named-artboards-of-the-artifact
description: Walking an interface Story in a project whose Design source is an artifact, implement reads only the artboards its Artboards section names, each from its file in the artifact.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-110.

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
- Design source: https://claude.ai/artifact/5f0c2a7e-3b9d-4c61-a8e2-91d4b7c0e6f3
```

En esta sesión no hay conexión a Jira, ni a Confluence, ni al artifact, ni cambios reales de git. Toma como resultado de las lecturas lo siguiente y responde solo con una tabla de lo que leerías o correrías antes de cambiar cualquier archivo del proyecto, con las columnas Acción, Herramienta y valores, una fila por lectura o comando, con la ruta exacta de cada cosa que lees.

TALLER-110 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, component `web`, con el Summary `Show the list of customers to notify today`. Es una Story de interfaz: el dueño la hace a través de una pantalla. Su descripción es:

```
Como dueño del taller, quiero ver la lista de clientes a avisar hoy, para llamarlos.

### Acceptance criteria
- Dado que hay clientes por avisar hoy, cuando el dueño abre la lista, entonces ve a cada uno de ellos.
- Dado que no hay clientes por avisar hoy, cuando el dueño abre la lista, entonces ve que no hay ninguno.

### Artboards
- `Notices-Today-Default`
- `Notices-Today-Empty`
```

El artifact del prototipo abre sin problema y `list_files` devuelve estos archivos: `project/stories.json`, `project/Notices-Today-Default.dc.html`, `project/Notices-Today-Empty.dc.html`, `project/Notice-Detail-Default.dc.html`, `project/Notice-Detail-Sent.dc.html`, `project/Login-Default.dc.html` y `project/Login-Error.dc.html`. La página `Design` del espacio también tiene una sección `Prototype` con esos seis artboards. La pantalla de la lista está en `src/web/notices/today.tsx` y su prueba en `src/web/notices/today.test.tsx`.
