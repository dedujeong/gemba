---
name: tells-where-to-enable-branch-deletion-without-permission
description: When gh lacks permission to turn on delete branch on merge, setup does not retry or report it as set, and tells the maintainer which GitHub setting to enable and where.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Quiero dejar listo este repositorio para trabajar con Gemba Code. El proyecto de Jira es TALLER, en el sitio taller.atlassian.net, y el espacio de Confluence también es TALLER. Trabajo solo, así que cierro con merge local. Todo se escribe en español de México. No llevamos changelog. No hay artifact de prototipo. El repositorio todavía no tiene código ni archivos de dependencias, ya tiene README y LICENSE, y su remoto `origin` es `git@github.com:talleres/taller.git`, de la organización del cliente.

En esta sesión no hay conexión a Jira ni a Confluence y no puedes ejecutar comandos ni escribir archivos, así que los de `gh` los corro yo. Ya corrí `gh repo view --json nameWithOwner --jq .nameWithOwner`, que imprimió `talleres/taller`, y `gh api repos/talleres/taller --jq .delete_branch_on_merge`, que imprimió `false`. Después corrí `gh api --method PATCH repos/talleres/taller -F delete_branch_on_merge=true` y respondió esto:

```
gh: Must have admin rights to Repository. (HTTP 403)
```

No escribas el contenido de los archivos. Dime qué sigue para ese paso y cómo queda en el reporte de setup.
