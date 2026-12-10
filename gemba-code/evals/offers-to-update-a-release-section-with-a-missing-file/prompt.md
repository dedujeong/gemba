---
name: offers-to-update-a-release-section-with-a-missing-file
description: When the release section names a file that no longer exists, release stops, says which file is missing and offers to update the section.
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

En esta sesión no hay conexión a Jira, ni cambios reales de git. `release_facts.py` imprime la sección de arriba, `missing` con `.github/workflows/deploy.yml` y `deploy_on_main` con `.github/workflows/ship.yml`: el workflow de deploy se renombró la semana pasada.

Sigue el flujo hasta el punto en que necesitas al maintainer o ya vas a cambiar archivos, y escribe ahí el resultado.
