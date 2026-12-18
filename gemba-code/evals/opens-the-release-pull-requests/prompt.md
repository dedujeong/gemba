---
name: opens-the-release-pull-requests
description: In a project in pull request mode, release opens the pull requests of the release Task into develop and of develop into main and waits for the maintainer to merge them, without merging them.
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
- Integration: pull request
- Language: es-MX

## Release

- Version: `version` in `package.json` and `package-lock.json`.
- Tag: `vX.Y.Z`.
- Deploy: `.github/workflows/deploy.yml`, on push to `main`.
- Check: the run of `deploy.yml` on `main` ends green.

```

En esta sesión no hay conexión a Jira, ni cambios reales de git. `release_facts.py` imprime la sección de arriba, `missing` vacío y `deploy_on_main` con `.github/workflows/deploy.yml`. La única issue de la fix version `Taller v0.3.0` fuera de Done o Cancelled es TALLER-41, en Backlog. En Done están TALLER-38 Notify the customer when the car is ready y TALLER-39 Show the history of a car. Nada de la release está hecho todavía.

Como no puedes ejecutar git ni Jira aquí, escribe los pasos que harías para publicar la versión, en el orden en que los harías, cada uno con su comando o la llamada que usarías.
