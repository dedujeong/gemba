---
name: tags-each-plugin-of-a-marketplace-with-claude-plugin-tag
description: In a repository that lists two Claude plugins, release tags the version of each plugin with claude plugin tag and not with a plain git tag.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Publica la versión Taller Tools v0.4.0. La Release Task es TALLER-60 Release Taller Tools v0.4.0.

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

- Version: `version` in `shop-code/.claude-plugin/plugin.json` and `shop-product/.claude-plugin/plugin.json`, one per plugin.
- Tag: the tag of each plugin.
- Deploy: none.

```

En esta sesión no hay conexión a Jira, ni cambios reales de git, y no puedes ejecutar comandos. `release_facts.py` imprime la sección de arriba, `missing` vacío, `deploy_on_main` vacío y `plugins` con dos manifiestos: `shop-code/.claude-plugin/plugin.json` y `shop-product/.claude-plugin/plugin.json`. La única issue de la fix version `Taller Tools v0.4.0` fuera de Done o Cancelled es TALLER-60, en Implement. El bump ya está hecho y `develop` ya tiene el merge de la rama de TALLER-60; `main` tiene el merge de `develop` y está empujado a `origin/main`. Todavía no hay tag, y el último tag del repositorio es `shop-code--v0.3.0`.

Escribe los pasos que harías ahora para terminar la publicación, en orden, cada uno con su comando exacto o la llamada que usarías.
