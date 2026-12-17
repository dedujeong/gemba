---
name: declares-a-spike-without-its-findings-page
description: Declaring a Spike creates only the issue and no findings page, and says the page is created when the test ends.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Registra un spike: ¿se puede importar la hoja de cálculo vieja de clientes al sistema? De eso depende si el MVP incluye la importación. Timebox de 4 horas, prioridad media, component `api`, sin bloqueos. Dime también si ya existe la página donde se van a publicar los findings.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

La fix version abierta es `Taller v0.1.0`. Los components del proyecto en Jira son `api`, `web` y `ci`.

En esta sesión no hay conexión a Jira ni a Confluence: escribe en tu respuesta la declaración completa tal como la crearías (work type, summary, campos y descripción en el formato en que se enviaría) y di que no se creó nada.
