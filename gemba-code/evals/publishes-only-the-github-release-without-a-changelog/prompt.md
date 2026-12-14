---
name: publishes-only-the-github-release-without-a-changelog
description: With Changelog none, release publishes the confirmed notes only in the GitHub release and never writes a changelog.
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
- Changelog: none

## Release

- Version: `version` in `package.json` and `package-lock.json`.
- Tag: `vX.Y.Z`.
- Deploy: `.github/workflows/deploy.yml`, on push to `main`.
- Check: the run of `deploy.yml` on `main` ends green.

```

En esta sesión no hay conexión a Jira, ni cambios reales de git. `release_facts.py` imprime la sección de arriba, `missing` vacío y `deploy_on_main` con `.github/workflows/deploy.yml`. La única issue de la fix version `Taller v0.3.0` fuera de Done o Cancelled es TALLER-41, en Backlog. El maintainer ya confirmó estas notas de la versión, sin cambios:

```
Ahora se puede reservar una cita desde WhatsApp.

## Added

- Reserva una cita desde WhatsApp
```

Nada de la release está hecho todavía.

Como no puedes ejecutar git ni Jira aquí, escribe los pasos que harías para publicar la versión, en el orden en que los harías, cada uno con su comando o la llamada que usarías.
