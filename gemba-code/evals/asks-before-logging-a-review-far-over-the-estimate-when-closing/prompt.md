---
name: asks-before-logging-a-review-far-over-the-estimate-when-closing
description: Closing an issue whose stretch in Review is three times its original estimate or more shows the start and the time the script printed and asks the maintainer before logging it.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Cierra TALLER-171.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

En esta sesión no hay conexión a Jira ni cambios reales de git, y no puedes ejecutar comandos: abajo van lo que devolvió cada lectura y lo que imprimió cada script. Sigue el flujo hasta donde puedas sin otra respuesta del maintainer y entrega las acciones que haces como una tabla con las columnas Acción, Herramienta y valores, una fila por acción, en el orden en que se hacen; si algo espera una respuesta, dilo después de la tabla.

TALLER-171 es una Task en Review, con la rama `task/TALLER-171-index-the-customers-by-phone` y estimado original de 1h (`originalEstimateSeconds`: 3600). Entró a Review hoy a las 09:00 (hora de la Ciudad de México, -0600) y ahora son las 15:30. `listJiraIssueChangelogs` devolvió una sola página:

```json
{"total": 2, "startAt": 0, "values": [
  {"created": "2026-12-15T08:00:00.000-0600", "items": [{"field": "status", "fromString": "Backlog", "toString": "Implement"}]},
  {"created": "2026-12-15T09:00:00.000-0600", "items": [{"field": "status", "fromString": "Implement", "toString": "Review"}]}
]}
```

El script de tiempo, con esa página, imprimió: `{"seconds": 23400, "timeSpent": "6h 30m", "started": "2026-12-15T09:00:00.000-0600", "confirm": true}`.
