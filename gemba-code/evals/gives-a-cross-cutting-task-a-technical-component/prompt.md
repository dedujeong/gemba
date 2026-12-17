---
name: gives-a-cross-cutting-task-a-technical-component
description: A Task that cuts across the domains takes the technical component of the Code layout, not one of the domain components.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Declara una Task: agregar un logger de peticiones compartido, que usan tanto la API como la web. Prioridad media, estimado de 3 horas, sin bloqueos.

El CLAUDE.md del proyecto tiene este contenido:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX

## Code layout

- `api`, domain, `src/api/`.
- `web`, domain, `src/web/`.
- `shared`, technical, `src/shared/`.
- Lo que cambia junto queda junto, y un dominio depende de otro solo por su archivo de entrada, en una sola dirección.
- Validador: `pnpm check-layout`.
```

La fix version abierta es `Taller v0.1.0`. Los components del proyecto en Jira son `api`, `web` y `shared`.

En esta sesión no hay conexión a Jira ni a Confluence: escribe en tu respuesta la declaración completa tal como la crearías (work type, summary, campos y descripción en el formato en que se enviaría) y di que no se creó nada.
