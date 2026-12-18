---
name: moves-the-epic-to-implement-with-its-first-child
description: Taking the first child of an Epic in Backlog moves the Epic to Implement with the script of the plugin, right after the child, and the report says the state the Epic moved to.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-71.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecuta código. Entrega cada acción como una fila de una tabla con las columnas Acción, Herramienta y valores (los argumentos exactos de la llamada o el comando), en el orden en que se hacen, solo las de tomar el issue hasta antes de explorar el código, y después, con tus palabras, lo que le dirías al maintainer.

TALLER-71 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, component `web`, con el Summary `Show the phone of each customer in today's list`, y su parent es el Epic TALLER-70, que está en Backlog. Los hijos de TALLER-70 son TALLER-71, TALLER-72 y TALLER-73, los tres en Backlog hasta ahora; ninguno está tomado. Su criterio: dado un cliente de la lista de hoy, cuando se ve la lista, entonces se ve su teléfono.
