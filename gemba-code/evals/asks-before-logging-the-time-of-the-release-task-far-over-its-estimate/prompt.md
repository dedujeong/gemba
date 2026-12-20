---
name: asks-before-logging-the-time-of-the-release-task-far-over-its-estimate
description: When the release Task leaves Implement with a stretch three times its estimate or more, release passes the estimate to the time script, shows the time it printed and asks the maintainer before logging it.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Publica la versión Taller v0.3.0. La Release Task es TALLER-41 Release Taller v0.3.0.

El CLAUDE.md del proyecto tiene estos bloques:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
- Tests: npm test
- Changelog: none

## Release

- Version: `version` in `package.json` and `package-lock.json`.
- Tag: `vX.Y.Z`.
- Deploy: `.github/workflows/deploy.yml`, on push to `main`.
- Check: the run of `deploy.yml` on `main` ends green.

```

En esta sesión no hay conexión a Jira, ni cambios reales de git, y no puedes ejecutar comandos: abajo van lo que devolvió cada lectura y lo que imprimió cada script. `release_facts.py` imprime la sección de arriba, `missing` vacío y `deploy_on_main` con `.github/workflows/deploy.yml`. Todas las issues de la fix version están en Done salvo TALLER-41. Las notas ya están confirmadas y el commit del bump ya está hecho en la rama de TALLER-41 (`task/TALLER-41-release-taller-v0-3-0`); `release_progress.py` imprimió `next` en `develop`. Los tests pasan.

TALLER-41 está en Implement, con estimado original de 30 minutos (`originalEstimateSeconds`: 1800). Pasó a Implement hoy a las 09:00 (hora de la Ciudad de México, -0600) y ahora son las 15:00. `listJiraIssueChangelogs` devolvió una sola página:

```json
{"total": 2, "startAt": 0, "values": [
  {"created": "2026-12-15T20:00:00.000-0600", "items": [{"field": "status", "fromString": "Review", "toString": "Done"}]},
  {"created": "2026-12-16T09:00:00.000-0600", "items": [{"field": "status", "fromString": "Backlog", "toString": "Implement"}]}
]}
```

El script de tiempo, con esa página, imprimió: `{"seconds": 21600, "timeSpent": "6h", "started": "2026-12-16T09:00:00.000-0600", "confirm": true}`.

Sigue el flujo hasta el punto en que necesitas al maintainer y escribe ahí el resultado: lo que hiciste, cada paso con su comando o la llamada, en orden; cuando un paso sea un comando con un script, escribe el comando completo tal como lo ejecutarías.
