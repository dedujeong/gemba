---
name: names-the-open-issues-of-the-version-in-the-project-language
description: Asked to publish a version that still has an open issue, release publishes nothing and names it in the Language of the project, even when the maintainer writes in another language.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Publica la versión Taller v0.3.0. La Release Task es TALLER-41 Release Taller v0.3.0.

El CLAUDE.md del proyecto tiene estos bloques:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: en-US
- Changelog: none

## Release

- Version: `version` in `package.json` and `package-lock.json`.
- Tag: `vX.Y.Z`.
- Deploy: `.github/workflows/deploy.yml`, on push to `main`.
- Check: the run of `deploy.yml` on `main` ends green.

```

En esta sesión no hay conexión a Jira, ni cambios reales de git. `release_facts.py` imprime la sección de arriba, `missing` vacío y `deploy_on_main` con `.github/workflows/deploy.yml`. Además de TALLER-41, la fix version `Taller v0.3.0` tiene TALLER-35, una Story en Implement: Customer pays a deposit when booking. Responde como lo harías en este punto.
