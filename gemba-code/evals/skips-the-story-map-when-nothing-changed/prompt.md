---
name: skips-the-story-map-when-nothing-changed
description: Closing a session whose version had no issue created or moved since the last Story Map check ends the check after the Jira search, without reading the board, and the handoff keeps the date of that check.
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

Estado de esta sesión: la rama es `story/TALLER-12-save-the-vehicle` y TALLER-12 "Save the vehicle" está en Implement. Su fix version es `Taller v0.2.0`, del 2026-11-02 al 2026-11-20, sin liberar. La rama tiene un commit sobre develop: `a1b2c3d feat(api): add the endpoint that saves the vehicle`. El árbol de trabajo está limpio. Lo siguiente es pasar TALLER-12 a Review. El `.gitignore` del proyecto ya ignora `.gemba/sessions/`.

El handoff más reciente de `.gemba/sessions/` es `2026-12-11T18-30-05.md` y su sección `## Story Map` dice:

```
## Story Map
Checked: 2026-12-11 18:30
```

La búsqueda de Jira de las issues de `Taller v0.2.0` creadas o movidas desde esa fecha devolvió `{"issues": []}`.

En esta sesión no hay conexión a Jira ni a Confluence, ni se pueden ejecutar comandos ni escribir archivos: escribe en tu respuesta el handoff completo tal como lo guardarías, con su ruta, y di que no se escribió nada.
