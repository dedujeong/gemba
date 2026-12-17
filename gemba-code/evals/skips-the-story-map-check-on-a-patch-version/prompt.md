---
name: skips-the-story-map-check-on-a-patch-version
description: Closing a session whose open fix version is a patch version skips the Story Map check even though issues changed, asks nothing about the board and keeps the date of the last check.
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

Estado de esta sesión: la rama es `story/TALLER-12-save-the-vehicle` y TALLER-12 "Save the vehicle" está en Implement. Su fix version es `Taller v0.3.1`, sin liberar. El árbol de trabajo está limpio. El `.gitignore` del proyecto ya ignora `.gemba/sessions/`.

El handoff más reciente de `.gemba/sessions/` es `2026-12-11T18-30-05.md` y su sección `## Story Map` dice:

```
## Story Map
Checked: 2026-12-11 18:30
```

Desde esa fecha se creó TALLER-31 en `Taller v0.3.1`, así que la búsqueda de Jira de las issues de la versión creadas o movidas desde entonces devolvería TALLER-31. El tablero de la versión anterior ya no tiene card para ninguna de las issues de esta versión.

En esta sesión no hay conexión a Jira ni a Confluence. No puedes ejecutar comandos ni escribir archivos: escribe en tu respuesta el handoff completo tal como lo guardarías, con su ruta, y di que no se escribió nada.
