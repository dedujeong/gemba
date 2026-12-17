---
name: proposes-a-new-component-with-its-line-of-the-code-layout
description: When no component of the project fits, start proposes one new broad component of type domain, says it is new, proposes its line of Code layout with name, type and path, and does not write it to the CLAUDE.md.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Declara una Story: como cliente del taller, quiero recibir por correo el resumen semanal de mis servicios, para saber en qué va mi auto. Es el proceso que arma y manda ese correo cada semana; no vive en la API ni en la web. Prioridad media, estimado de 4 horas, sin Epic y sin bloqueos. Su único criterio ya está decidido: dado un cliente con servicios en la semana, cuando llega el día del resumen, entonces recibe un correo con ellos. No hay más reglas, ni fuera de alcance, ni dudas pendientes: declárala sin hacer preguntas.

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

La fix version abierta es `Taller v0.1.0`. Los components del proyecto en Jira son `api`, `web` y `shared`. Esta historia no tiene pantalla.

En esta sesión no hay conexión a Jira ni a Confluence: escribe en tu respuesta la declaración completa tal como la crearías (work type, summary, campos y descripción en el formato en que se enviaría) y di que no se creó nada.
