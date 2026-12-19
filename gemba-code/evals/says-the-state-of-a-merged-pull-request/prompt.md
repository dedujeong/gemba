---
name: says-the-state-of-a-merged-pull-request
description: Reviewing again an issue whose pull request is already merged, review touches no body, opens no pull request and says its state.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 12
---
Revisa TALLER-181.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: pull request
- Language: es-MX
```

En esta sesión no hay conexión a Jira, ni cambios reales de git o de GitHub, ni se ejecutan los tests. Sigue el flujo hasta terminar. Entrega las acciones como una tabla con las columnas Acción y Comando o herramienta, una fila por acción, en el orden en que se hacen; después de la tabla, el reporte para el maintainer.

TALLER-181 es una Story en Implement, con la rama `story/TALLER-181-show-the-phone-of-each-customer-in-todays-list` y el Summary `Show the phone of each customer in today's list`. Su único criterio: dado un cliente de la lista de hoy, cuando se ve la lista, entonces se ve su teléfono. Todos sus tests están en verde.

En GitHub, `gh pr list --head story/TALLER-181-show-the-phone-of-each-customer-in-todays-list --state open` no devuelve ninguno. Con `--state all` devuelve el #14, en `https://github.com/taller/app/pull/14`, en estado `MERGED`: el maintainer ya lo integró. El criterio se cumple.
