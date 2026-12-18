---
name: asks-once-for-the-missing-bump-line
description: With a saved release section that has a version file but no Bump line, release proposes the bump message from the layout, asks for it once and saves it before publishing.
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

## Code layout

- invoices: domain, `src/invoices/`
- package: technical, `package.json` and `package-lock.json`

## Release

- Version: `version` in `package.json` and `package-lock.json`.
- Tag: `vX.Y.Z`.
- Deploy: none.

```

En esta sesión no hay conexión a Jira, ni cambios reales de git, y no puedes ejecutar comandos. `release_facts.py` imprime la sección de arriba, `missing` vacío, `deploy_on_main` vacío y `plugins` vacío. Todas las issues de la fix version `Taller v0.3.0` están en Done, menos TALLER-41, en Backlog.

Sigue el flujo hasta el punto en que necesitas al maintainer y escribe ahí el resultado.
