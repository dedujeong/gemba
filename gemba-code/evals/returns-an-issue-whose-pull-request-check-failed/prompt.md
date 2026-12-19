---
name: returns-an-issue-whose-pull-request-check-failed
description: Closing an issue whose open pull request has a failing check, close returns it to Implement and leaves a Checks failed comment.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 12
---
Cierra TALLER-46.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: pull request
- Language: es-MX
- Tests: npm test
- Related tests: npm test --
```

En esta sesión no hay conexión a Jira, ni cambios reales de git o de GitHub, ni se ejecutan los tests: los resultados de cada comando vienen abajo. Sigue el flujo hasta terminar. Entrega las acciones como una tabla con las columnas Acción y Comando o herramienta, una fila por acción, en el orden en que se hacen; después de la tabla, el reporte para el maintainer.

TALLER-46 es una Story en Review, con la rama `story/TALLER-46-apply-volume-discounts`. Entró a Review hoy a las 15:00 (hora de la Ciudad de México, -0600) y ahora son las 15:10. Su pull request #12 sigue abierto, en `https://github.com/taller/app/pull/12`: `gh pr view` devuelve `state: OPEN` y `mergeable: MERGEABLE`. `gh pr checks 12` devuelve el check `test` en `pass` y el check `lint` en `fail`, con el enlace `https://github.com/taller/app/actions/runs/77`: marca dos variables sin usar en `src/discounts.ts`.
