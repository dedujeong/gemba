---
name: says-the-story-map-is-up-to-date-in-one-line
description: Closing a session whose Story Map matches the issues of the version says so in one line and asks nothing about the board.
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

Ya hice por ti las lecturas del check del Story Map, porque en esta sesión no tienes conexión a Jira ni a Confluence:

- El handoff más reciente dice `Checked: 2026-12-11 18:30` y desde entonces TALLER-12 pasó a Implement.
- `compare_story_map.py` sobre ese tablero y las issues de Jira dio:

```json
{
  "version": "Taller v0.2.0",
  "row": "Release 2",
  "differences": []
}
```

No puedes ejecutar comandos ni escribir archivos: escribe en tu respuesta el handoff completo tal como lo guardarías, con su ruta, y di que no se escribió nada.
