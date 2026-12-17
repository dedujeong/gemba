---
name: writes-the-handoff-without-the-check-when-gemba-product-is-missing
description: When compare_story_map.py is in neither place, session-close says the check needs Gemba Product, writes the handoff without it and keeps the date of the last check.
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

El handoff más reciente de `.gemba/sessions/` dice `Checked: 2026-12-11 18:30` y desde entonces se creó TALLER-15 en `Taller v0.2.0`, así que habría que leer el tablero. Busqué `compare_story_map.py` y no está: `~/.claude/plugins/cache/*/gemba-product/` no existe en esta máquina y `../../../gemba-product/skills/story-map/scripts/compare_story_map.py`, desde la carpeta de la skill, tampoco existe.

En esta sesión no hay conexión a Jira ni a Confluence. No puedes ejecutar comandos ni escribir archivos: escribe en tu respuesta el handoff completo tal como lo guardarías, con su ruta, y di que no se escribió nada.
