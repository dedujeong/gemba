---
name: follows-the-saved-release-section
description: In a project whose CLAUDE.md already has a release section, release follows it without proposing the plan again or reading the repository to decide it anew.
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

En esta sesión no hay conexión a Jira, ni cambios reales de git. `release_facts.py` imprime la sección de arriba, `missing` vacío y `deploy_on_main` con `.github/workflows/deploy.yml`. El repositorio también tiene `.github/workflows/backup.yml`, que corre con `schedule`.

Sigue el flujo hasta el punto en que necesitas al maintainer o ya vas a cambiar archivos, y escribe ahí el resultado.
