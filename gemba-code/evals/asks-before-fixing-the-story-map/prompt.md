---
name: asks-before-fixing-the-story-map
description: Closing a session whose Story Map differs from Jira shows each difference with its issue and the proposed fix, asks the task of a Story with no card and writes nothing on the board without the maintainer's yes.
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

- El handoff más reciente dice `Checked: 2026-12-11 18:30` y desde entonces se creó TALLER-15 en `Taller v0.2.0`.
- El tablero «Taller: Story Map» tiene las tasks `Register the vehicle` y `Book a service`.
- `compare_story_map.py` sobre ese tablero y las issues de Jira dio:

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

No puedes ejecutar comandos ni escribir archivos ni en el tablero: responde como lo harías en este punto del cierre.
