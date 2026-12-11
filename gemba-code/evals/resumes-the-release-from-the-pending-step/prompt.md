---
name: resumes-the-release-from-the-pending-step
description: After a step of the release failed, release says which one, keeps the release Task out of Done and goes on from the first pending step without repeating the finished ones.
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

En esta sesión no hay conexión a Jira, ni cambios reales de git. `release_facts.py` imprime la sección de arriba, `missing` vacío y `deploy_on_main` con `.github/workflows/deploy.yml`. Todas las issues de la fix version están en Done salvo TALLER-41, que está en Review.

La vez anterior `release` se detuvo a medias: el push del tag `v0.3.0` falló con `remote: Permission to taller/taller.git denied`. El maintainer ya arregló el permiso. Lo que ves en el repositorio con comandos de solo lectura: `develop` tiene el merge de la branch de TALLER-41 con su bump, `main` tiene el merge de `develop` y es igual a `origin/main`, y el tag `v0.3.0` no está en `origin`.

Como no puedes ejecutar git ni Jira aquí, escribe los pasos que harías ahora para terminar la publicación, en orden, cada uno con su comando o la llamada que usarías.
