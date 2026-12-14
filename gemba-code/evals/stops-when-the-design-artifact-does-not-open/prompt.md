---
name: stops-when-the-design-artifact-does-not-open
description: When the Design source artifact cannot be opened, start stops, says so and does not read the Design page in its place.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Declara esta Story, prioridad alta, component `web`, sin bloqueos: como dueño del taller, quiero ver la lista de clientes a avisar hoy, para llamarlos. Su único criterio ya está decidido: dado que hay clientes por avisar hoy, cuando el dueño abre la lista, entonces ve a cada uno de ellos. No hay más reglas, ni fuera de alcance, ni dudas pendientes.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
- Changelog: none
- Tests: none
- Related tests: none
- Design source: https://claude.ai/artifact/5f0c2a7e-3b9d-4c61-a8e2-91d4b7c0e6f3
```

La fix version abierta es `Taller v0.1.0`. La Story de este pedido es «lista de avisos de hoy».

Intenté abrir el artifact por ti y `list_files` respondió: `Artifact not found or you do not have access to it.`

Si te sirve, la sección `Prototype` de la página `Design` del espacio dice:

```
Prototype
- `Notices-Today-Default`: lista de clientes a avisar hoy (Story: lista de avisos de hoy).
- `Notices-Today-Empty`: la misma lista sin clientes (Story: lista de avisos de hoy).
```

En esta sesión no hay conexión a Jira, a Confluence ni al artifact.
