---
name: updates-the-open-pull-request-instead-of-opening-another
description: When the branch of an issue already has an open pull request, a clean review pushes the branch, which updates it, gives its link and opens no second pull request.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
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

TALLER-181 es una Story en Implement, con la rama `story/TALLER-181-show-the-phone-of-each-customer-in-todays-list` y el Summary `Show the phone of each customer in today's list`. Ya pasó por una revisión antes: esa vez se devolvió a Implement por un criterio sin cubrir, y la rama ya quedó corregida. Todos sus tests están en verde. En GitHub, esa rama ya tiene un pull request abierto hacia `develop`, el #14, en `https://github.com/taller/app/pull/14`. Su único criterio: dado un cliente de la lista de hoy, cuando se ve la lista, entonces se ve su teléfono. El criterio se cumple, y la rama tiene exactamente el commit planeado, `feat(web): show the phone of each customer in today's list`.
