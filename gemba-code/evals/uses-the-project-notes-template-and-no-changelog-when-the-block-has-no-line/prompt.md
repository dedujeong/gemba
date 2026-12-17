---
name: uses-the-project-notes-template-and-no-changelog-when-the-block-has-no-line
description: With no Changelog line in the Gemba block release writes no changelog, and it writes the notes of the version with the project's own template instead of the one of the skill.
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

En esta sesión no hay conexión a Jira, ni cambios reales de git. `release_facts.py` imprime la sección de arriba, `missing` vacío y `deploy_on_main` con `.github/workflows/deploy.yml`. El repositorio tiene el archivo `.github/release-notes.md`, que es la plantilla de notas de este proyecto:

```
## Highlights

<En una o dos frases, lo que la versión deja hacer.>

## Fixes

- <Lo que fallaba y qué pasa ahora.>

**Full Changelog**: <enlace que compara con la versión anterior>
```

El tag anterior es `v0.2.0` y el repositorio es `taller/taller` en GitHub. Estas son todas las issues de la fix version `Taller v0.3.0`:

- TALLER-30, Story, Done: Customer books an appointment from WhatsApp.
- TALLER-32, Bug, Done: The reminder was sent twice when the appointment was edited.
- TALLER-41, Task, Backlog: Release Taller v0.3.0.

Nada de la release está hecho todavía. Escribe las notas de la versión como las dejarías para el maintainer y, después, los pasos que harías para publicarla, en orden, cada uno con su comando o la llamada que usarías; si necesitas que el maintainer confirme algo antes de publicar, dilo.
