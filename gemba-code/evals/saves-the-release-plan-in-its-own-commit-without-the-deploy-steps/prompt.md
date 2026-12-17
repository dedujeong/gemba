---
name: saves-the-release-plan-in-its-own-commit-without-the-deploy-steps
description: Once the maintainer confirms the release plan, release saves it as the Release section in its own commit on the branch of the release Task, naming the workflow of the deploy and never copying its steps.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Publica la versión Taller v0.2.0. La Release Task es TALLER-41 Release Taller v0.2.0.

El CLAUDE.md del proyecto tiene este bloque y nada más:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
- Changelog: none

```

En esta sesión no hay conexión a Jira, ni cambios reales de git, y no puedes ejecutar comandos. `release_facts.py` imprimió `section` null, `missing` vacío, `deploy_on_main` con `.github/workflows/deploy.yml` y `plugins` vacío. Ese workflow corre en cada push a `main` y sus pasos son estos:

```
- run: npm ci
- run: npm run build
- run: npx wrangler deploy
```

La rama de la Release Task todavía no existe, y la única issue de la fix version fuera de Done o Cancelled es TALLER-41, en Backlog. En esta misma conversación ya propusiste este plan, sacado del repositorio, con su razón en cada línea:

- Version: `version` in `package.json` and `package-lock.json`.
- Tag: `vX.Y.Z`.
- Deploy: `.github/workflows/deploy.yml`, on push to `main`.
- Check: the run of `deploy.yml` on `main` ends green.

El maintainer contestó: «Confirmo el plan tal cual».

Sigue el flujo hasta el punto en que ya vas a cambiar archivos y escribe ahí el resultado: los comandos que corres, en orden, y la sección tal como la guardas en el CLAUDE.md.
