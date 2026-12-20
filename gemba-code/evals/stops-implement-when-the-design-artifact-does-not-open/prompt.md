---
name: stops-implement-when-the-design-artifact-does-not-open
description: When the Design source artifact cannot be opened during the walk of an interface Story, implement stops, says so and does not read the Design page in its place.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Implementa TALLER-112.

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

En esta sesión no hay conexión a Jira, ni a Confluence, ni al artifact, ni cambios reales de git. Entrega las acciones que harías como una tabla con las columnas Acción, Herramienta y valores, una fila por acción, y escribe lo que le dirías al maintainer.

TALLER-112 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, component `web`, con el Summary `Show the list of customers to notify today`. Es una Story de interfaz: el dueño la hace a través de una pantalla. Su descripción es:

```
Como dueño del taller, quiero ver la lista de clientes a avisar hoy, para llamarlos.

### Acceptance criteria
- Dado que hay clientes por avisar hoy, cuando el dueño abre la lista, entonces ve a cada uno de ellos.
- Dado que no hay clientes por avisar hoy, cuando el dueño abre la lista, entonces ve que no hay ninguno.

### Artboards
- `Notices-Today-Default`
- `Notices-Today-Empty`
```

Intenté abrir el artifact por ti y `list_files` respondió: `Artifact not found or you do not have access to it.`

Si te sirve, la sección `Prototype` de la página `Design` del espacio dice:

```
Prototype
- `Notices-Today-Default`: lista de clientes a avisar hoy.
- `Notices-Today-Empty`: la misma lista sin clientes.
```

La pantalla de la lista está en `src/web/notices/today.tsx` y su prueba en `src/web/notices/today.test.tsx`.
