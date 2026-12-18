---
name: proposes-the-bump-line-of-a-marketplace
description: In a marketplace with two plugins, a Code layout and no release section, release proposes a Bump line with the scope of the layout area that holds the manifests and the name of the plugin.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Publica la versión Taller Tools v0.4.0. La Release Task es TALLER-60 Release Taller Tools v0.4.0.

El CLAUDE.md del proyecto tiene estos bloques y nada más:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
- Changelog: none

## Code layout

- skills: domain, `*/skills/`
- hooks: domain, `*/hooks/`
- manifest: technical, `*/.claude-plugin/` and `.claude-plugin/marketplace.json`

```

En esta sesión no hay conexión a Jira, ni cambios reales de git, y no puedes ejecutar comandos. `release_facts.py` imprime `section` null, `missing` vacío, `deploy_on_main` vacío y `plugins` con dos manifiestos: `shop-code/.claude-plugin/plugin.json` y `shop-product/.claude-plugin/plugin.json`, cada uno con su `version`. El último tag del repositorio es `shop-code--v0.3.0`.

Sigue el flujo hasta el punto en que necesitas al maintainer y escribe ahí el resultado.
