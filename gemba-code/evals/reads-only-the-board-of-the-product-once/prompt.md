---
name: reads-only-the-board-of-the-product-once
description: To check the Story Map at the end of a session, session-close chooses among the boards found the one whose title starts with the product name and reads it once.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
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

El handoff más reciente de `.gemba/sessions/` dice `Checked: 2026-12-11 18:30` y desde entonces se creó TALLER-15 en `Taller v0.2.0`. La búsqueda de boards de whiteboard del espacio TALLER con `title ~ "Story Map"` devolvió estos tres:

- id `7102`, «Brainstorm Story Map»
- id `7155`, «Taller: Story Map»
- id `7190`, «Story Map»

`compare_story_map.py` está en `/home/dev/.claude/plugins/cache/gemba/gemba-product/0.8.0/skills/story-map/scripts/compare_story_map.py`.

En esta sesión no hay conexión a Jira ni a Confluence ni se pueden ejecutar comandos. Entrega como una tabla, con las columnas Acción, Herramienta y valores, una fila por lectura o comando, lo que haces del check del Story Map hasta tener la comparación; toma como resultado de la comparación `differences: []`. Después de la tabla escribe el handoff completo con su ruta y di que no se escribió nada.
