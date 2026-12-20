---
name: moves-the-epic-to-review-with-its-last-child
description: When a child of an Epic in Implement moves to Review and no child is left in Backlog or Implement, the Epic moves to Review with the script of the plugin, and the report says so.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Revisa TALLER-73.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecutan los tests. Sigue el flujo hasta mover el issue y lo que eso mueva, y entrega las acciones como una tabla con las columnas Acción, Herramienta y valores, una fila por acción; después, con tus palabras, lo que le dirías al maintainer.

TALLER-73 es una Story en Implement, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Show the phone of each customer in today's list`. Su construcción terminó y todos sus tests están en verde. Su parent es el Epic TALLER-70, que está en Implement. Los otros hijos de TALLER-70 son TALLER-71, en Done, y TALLER-72, en Review.
