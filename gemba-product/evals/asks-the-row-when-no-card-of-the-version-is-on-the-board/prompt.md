---
name: asks-the-row-when-no-card-of-the-version-is-on-the-board
description: When no card of the open version is on the board, the comparison gives no row, and story-map asks which row is the version's before naming any difference.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Revisa el Story Map contra la versión Reminders v0.3.0.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

En esta sesión no hay conexión a Jira ni a Confluence ni se pueden ejecutar comandos. Ya leí por ti el tablero «Reminders: Story Map», con las filas MVP, Release 2 y Later, y busqué en Jira las issues de la versión y de las cards del tablero. `compare_story_map.py` sobre ellos dio:

```json
{"version": "Reminders v0.3.0", "row": null, "differences": [
  {"kind": "missing-card", "key": "TALLER-7", "from": null, "to": null},
  {"kind": "missing-card", "key": "TALLER-8", "from": null, "to": null}
]}
```
