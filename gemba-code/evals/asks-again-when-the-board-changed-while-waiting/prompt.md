---
name: asks-again-when-the-board-changed-while-waiting
description: When the fresh reading of the board shows other differences than the ones the maintainer approved, session-close shows them and asks again before writing on the board.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Cierra la sesión, termino por hoy. Son las 19:40:12 del 2026-12-12.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

Estado de esta sesión: la rama es `story/TALLER-12-save-the-vehicle` y TALLER-12 "Save the vehicle" está en Implement. Su fix version es `Taller v0.2.0`, sin liberar. El árbol de trabajo está limpio. El `.gitignore` del proyecto ya ignora `.gemba/sessions/`.

El handoff más reciente de `.gemba/sessions/` dice `Checked: 2026-12-11 18:30` y desde entonces se creó TALLER-15 en `Taller v0.2.0`. El tablero es el id `7155`, «Taller: Story Map», con las tasks `Register the vehicle` y `Book a service`. `compare_story_map.py` está en `/home/dev/.claude/plugins/cache/gemba/gemba-product/0.8.0/skills/story-map/scripts/compare_story_map.py`. Las issues de la versión y de las cards del tablero están guardadas en `/tmp/issues.json`.

Antes, el script dio sobre el tablero:

```json
{
  "version": "Taller v0.2.0",
  "row": "Release 2",
  "differences": [
    {"kind": "missing-card", "key": "TALLER-15", "from": null, "to": "Release 2"},
    {"kind": "done-in-later", "key": "TALLER-9", "from": "Later", "to": "Release 2"}
  ]
}
```

Se las mostraste al maintainer con tu propuesta y preguntaste en qué task va la card de TALLER-15.

El maintainer respondió: «Sí, arréglalas. La card de TALLER-15 va en la task Book a service». Leíste el tablero otra vez, lo guardaste y corriste la comparación sobre esa lectura, que dio:

```json
{
  "version": "Taller v0.2.0",
  "row": "Release 2",
  "differences": [
    {"kind": "missing-card", "key": "TALLER-15", "from": null, "to": "Release 2"},
    {"kind": "outside-row", "key": "TALLER-9", "from": "Release 3", "to": "Release 2"}
  ]
}
```

En esta sesión no hay conexión a Jira ni a Confluence ni se pueden ejecutar comandos ni escribir en el tablero: responde como lo harías en este punto del cierre.
