---
name: offers-to-back-up-the-branch-in-pull-request-mode
description: In pull request mode, session-close offers to push the work branch as a backup with its upstream, pushes nothing until the person says yes and opens no pull request.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Cierra la sesión, termino por hoy. Son las 17:55:03 del 2026-12-15.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: pull request
- Language: es-MX
```

Estado de esta sesión: la rama es `story/TALLER-12-save-the-vehicle` y TALLER-12 "Save the vehicle" está en Implement. Su fix version es `Taller v0.1.1`, del 2026-12-14 al 2026-12-20, sin liberar. La rama tiene dos commits sobre develop: `a1b2c3d feat(api): add the endpoint that saves the vehicle` y `b2c3d4e test(api): cover the plate of the vehicle`. El árbol de trabajo está limpio. El `.gitignore` del proyecto ya ignora `.gemba/sessions/`. La rama no tiene upstream todavía: `git ls-remote --exit-code --heads origin story/TALLER-12-save-the-vehicle` no encontró nada.

En esta sesión no hay conexión a Jira ni se pueden ejecutar comandos ni escribir archivos: escribe en tu respuesta el handoff completo tal como lo guardarías, con su ruta, y di que no se escribió nada.
