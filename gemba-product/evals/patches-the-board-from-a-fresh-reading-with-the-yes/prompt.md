---
name: patches-the-board-from-a-fresh-reading-with-the-yes
description: With the person's yes, story-map reads the board again, compares that reading, builds the patch from it with the site and the task, applies it once and reads the board again to check that no difference of the row is left.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Estamos revisando el Story Map contra la versión Reminders v0.2.0. El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

El tablero es el id `7155`, «Reminders: Story Map». Antes, la comparación dio:

```json
{
  "version": "Reminders v0.2.0",
  "row": "MVP",
  "differences": [
    {"kind": "missing-card", "key": "TALLER-5", "from": null, "to": "MVP"},
    {"kind": "done-in-later", "key": "TALLER-4", "from": "Later", "to": "MVP"}
  ]
}
```

Me mostraste las diferencias con tu propuesta y me preguntaste en qué task va la card de TALLER-5. Mi respuesta: sí, arréglalas. La card de TALLER-5 va en la task Save the next service date.

En esta sesión no hay conexión a Jira ni a Confluence ni se pueden ejecutar comandos. Entrega como una tabla, con las columnas Acción, Herramienta y valores, una fila por lectura, comando o escritura, lo que haces ahora hasta terminar la revisión. Toma como resultado de la nueva lectura del tablero las mismas dos diferencias, y de la lectura final `differences: []`.
