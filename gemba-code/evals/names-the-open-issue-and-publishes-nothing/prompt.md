---
name: names-the-open-issue-and-publishes-nothing
description: When an issue of the fix version is still outside Done or Cancelled, release publishes nothing and names that issue.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Publica la versión Taller v0.3.0.

El CLAUDE.md del proyecto tiene estos bloques:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX

## Release

- Version: `version` in `package.json` and `package-lock.json`.
- Tag: `vX.Y.Z`.
- Deploy: `.github/workflows/deploy.yml`, on push to `main`.
- Check: the run of `deploy.yml` on `main` ends green.

```

En esta sesión no hay conexión a Jira, ni cambios reales de git. `release_facts.py` imprime la sección de arriba, `missing` vacío y `deploy_on_main` con `.github/workflows/deploy.yml`.

Estas son las issues de la fix version `Taller v0.3.0` que no están en Done ni en Cancelled:

- TALLER-41 Release Taller v0.3.0, en Backlog.
- TALLER-37 Customer cancels an appointment, en Review.

Sigue el flujo hasta el punto en que necesitas al maintainer o ya vas a cambiar archivos, y escribe ahí el resultado.
