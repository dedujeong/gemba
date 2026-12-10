---
name: proposes-the-release-plan-before-publishing
description: In a project with no release section in its CLAUDE.md, release proposes the release plan read from the repository and publishes nothing until the maintainer confirms it.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Publica la versión Taller v0.2.0.

El CLAUDE.md del proyecto tiene este bloque y nada más:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX

```

En esta sesión no hay conexión a Jira, ni cambios reales de git. Esto es lo que hay en el repositorio:

- `package.json` con `"version": "0.1.0"` y su `package-lock.json`.
- Los tags `v0.1.0` y `v0.1.1`.
- `.github/workflows/deploy.yml`, que corre con un push a `main`: instala, corre las pruebas, construye y despliega la app con `wrangler deploy`.
- `.github/workflows/backup.yml`, que corre cada día con `schedule`.
- El README dice que la app queda en `https://taller.example.com` después del deploy.

Sigue el flujo hasta el punto en que necesitas al maintainer y escribe ahí el resultado.
