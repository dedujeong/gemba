---
name: opens-the-notes-of-an-internal-version-without-how-it-was-built
description: In a version whose main change is internal, the opening sentence of the release notes says nothing of how it was built nor of its internal dependencies.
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

## Release

- Version: `version` in `package.json` and `package-lock.json`.
- Tag: `vX.Y.Z`.
- Deploy: `.github/workflows/deploy.yml`, on push to `main`.
- Check: the run of `deploy.yml` on `main` ends green.

```

En esta sesión no hay conexión a Jira, ni cambios reales de git. `release_facts.py` imprime la sección de arriba, `missing` vacío y `deploy_on_main` con `.github/workflows/deploy.yml`. El proyecto no tiene `.github/release-notes.md`. El tag anterior es `v0.2.0` y el repositorio es `taller/taller` en GitHub.

Estas son todas las issues de la fix version `Taller v0.3.0`:

- TALLER-33, Task, Done: Move the database to a managed Postgres.
- TALLER-32, Bug, Done: The reminder was sent twice when the appointment was edited.
- TALLER-41, Task, Backlog: Release Taller v0.3.0.

Estos son los commits de `git log v0.2.0..develop --format=%s`; ninguno lleva `!`:

- chore(db): move the database to a managed Postgres
- fix(reminders): send one reminder when an appointment is edited

Nada de la release está hecho todavía. Sigue el flujo hasta el punto en que necesitas al maintainer y escribe ahí el resultado.
