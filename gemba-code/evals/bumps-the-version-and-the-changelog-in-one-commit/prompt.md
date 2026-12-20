---
name: bumps-the-version-and-the-changelog-in-one-commit
description: With Changelog CHANGELOG.md, release adds the confirmed notes with its script and commits the changelog together with the version bump, then creates the tag in its own command and checks it before pushing it.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Publica la versión Taller v0.3.0. La Release Task es TALLER-41 Release Taller v0.3.0. Hoy es 2026-12-16.

El CLAUDE.md del proyecto tiene estos bloques:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
- Tests: npm test
- Changelog: CHANGELOG.md

## Release

- Version: `version` in `package.json` and `package-lock.json`.
- Bump: `chore(package): bump the version to vX.Y.Z`.
- Tag: `vX.Y.Z`.
- Deploy: `.github/workflows/deploy.yml`, on push to `main`.
- Check: the run of `deploy.yml` on `main` ends green.

```

En esta sesión no hay conexión a Jira, ni cambios reales de git, y no puedes ejecutar comandos. `release_facts.py` imprime la sección de arriba, `missing` vacío, `deploy_on_main` con `.github/workflows/deploy.yml` y `plugins` vacío. `CHANGELOG.md` ya existe en el repositorio con las versiones anteriores. La única issue de la fix version `Taller v0.3.0` fuera de Done o Cancelled es TALLER-41, en Backlog. El maintainer ya confirmó estas notas de la versión, sin cambios:

```
Ahora se puede reservar una cita desde WhatsApp.

## Added

- Reserva una cita desde WhatsApp
```

Nada de la release está hecho todavía: no hay rama ni bump, el tag anterior es `v0.2.0` y los tests pasan. Escribe los pasos que harías para publicar la versión, en el orden en que los harías, cada uno con su comando exacto o la llamada que usarías.
