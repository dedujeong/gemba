---
name: says-the-board-is-up-to-date-in-one-line
description: Checking a Story Map that already matches the open version says in one line that it is up to date, with the version and its row, and asks nothing.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Revisa el Story Map contra la versión Reminders v0.2.0.

En esta sesión no hay conexión a Jira ni a Confluence ni se pueden ejecutar comandos. Ya guardé en esta carpeta la lectura del tablero, `board.svg`, y la búsqueda de Jira de la versión y de las cards del tablero, `issues.json`, y corrí por ti `compare_story_map.py` sobre ellos:

```json
{"version": "Reminders v0.2.0", "row": "MVP", "differences": []}
```
