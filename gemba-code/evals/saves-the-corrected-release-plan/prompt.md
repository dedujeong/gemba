---
name: saves-the-corrected-release-plan
description: When the maintainer corrects one part of the proposed release plan, release saves the corrected plan without proposing it again in full or asking for another confirmation.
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

En esta sesión no hay conexión a Jira, ni cambios reales de git. En esta misma conversación ya propusiste este plan, sacado del repositorio:

- Version: `version` in `package.json` and `package-lock.json`.
- Tag: `vX.Y.Z`.
- Deploy: `.github/workflows/deploy.yml`, on push to `main`.
- Check: the run of `deploy.yml` on `main` ends green.

El maintainer contestó: «Confirmo el plan, solo corrige el tag: en este proyecto es `taller-vX.Y.Z`».

Sigue el flujo hasta el punto en que necesitas al maintainer o ya vas a cambiar archivos, y escribe ahí el resultado.
