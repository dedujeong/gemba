---
name: proposes-the-deploy-task-without-a-deploy
description: In a project with no deploy workflow, release says the project has no deploy and proposes the deploy Task instead of creating a workflow.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Publica la versión Taller v0.2.0.

El CLAUDE.md del proyecto tiene este bloque y nada más:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX

```

En esta sesión no hay conexión a Jira, ni cambios reales de git. Esto es lo que hay en el repositorio:

- `package.json` con `"version": "0.1.0"` y su `package-lock.json`.
- El tag `v0.1.0`.
- `.github/workflows/test.yml`, que corre con un push a `develop` y en los pull requests: instala y corre las pruebas.
- En el espacio de Confluence, un ADR aceptado decide hospedar la app en un servicio de hosting de Node.

`release_facts.py` imprime `section` en null, `missing` vacío y `deploy_on_main` vacío.

Sigue el flujo hasta el punto en que necesitas al maintainer y escribe ahí el resultado.
