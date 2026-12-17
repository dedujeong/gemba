---
name: asks-before-logging-a-review-far-over-the-estimate-when-returning-it
description: Returning an issue from Review to Implement passes its original estimate to the time script and, when the script asks for confirmation, shows the time and asks the maintainer before logging it.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Revisa TALLER-174.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecutan los tests, y no puedes ejecutar comandos: abajo van lo que devolvió cada lectura y lo que imprimió cada script. Sigue el flujo hasta terminar la revisión y entrega las acciones como una tabla con las columnas Acción, Herramienta y valores, una fila por acción, en el orden en que se hacen; cuando una acción sea un comando con un script, escribe el comando completo tal como lo ejecutarías. Si algo espera una respuesta del maintainer, dilo después de la tabla.

TALLER-174 es una Story en Implement, de la fix version `Taller v0.1.0`, con estimado original de 1h (`originalEstimateSeconds`: 3600). Todos sus tests están en verde. Sus criterios:

- Criterio 1: dado un cliente de la lista de hoy, cuando se ve la lista, entonces se ve su teléfono.
- Criterio 2: dado un cliente sin teléfono, cuando se ve la lista, entonces se ve que no tiene.

El diff de la rama implementa y prueba el criterio 1, pero no hace nada para el criterio 2: la lista muestra un espacio vacío para un cliente sin teléfono. El issue pasó a Review hoy a las 09:00 (hora de la Ciudad de México, -0600), cuando empezó esta revisión, que se interrumpió varias horas; ahora son las 15:30. `listJiraIssueChangelogs` devolvió una sola página:

```json
{"total": 3, "startAt": 0, "values": [
  {"created": "2026-12-15T07:30:00.000-0600", "items": [{"field": "status", "fromString": "Backlog", "toString": "Implement"}]},
  {"created": "2026-12-15T09:00:00.000-0600", "items": [{"field": "status", "fromString": "Implement", "toString": "Review"}]},
  {"created": "2026-12-15T15:30:00.000-0600", "items": [{"field": "status", "fromString": "Review", "toString": "Implement"}]}
]}
```

El script de tiempo, con esa página, imprimió: `{"seconds": 23400, "timeSpent": "6h 30m", "started": "2026-12-15T09:00:00.000-0600", "confirm": true}`.
