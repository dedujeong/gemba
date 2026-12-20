---
name: tells-where-to-set-up-the-repository-without-admin
description: When gh has no admin permission on the GitHub repository, setup does not invite the collaborator nor create the ruleset, says what to enable and where, and counts them as not configured.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Quiero dejar listo este repositorio para trabajar con Gemba Code. El proyecto de Jira es TALLER, en el sitio taller.atlassian.net, y el espacio de Confluence también es TALLER. Somos dos, así que integramos con pull request. Todo se escribe en español de México. No llevamos changelog. No hay artifact de prototipo. El repositorio todavía no tiene código ni archivos de dependencias, ya tiene README y LICENSE, y su remoto `origin` es `git@github.com:anaperez/taller.git`. Mi colaborador es Luis, su usuario de GitHub es `luisgarcia`.

En esta sesión no hay conexión a Jira ni a Confluence y no puedes ejecutar comandos ni escribir archivos, así que los de `gh` los corro yo. Ya corrí `gh repo view --json nameWithOwner --jq .nameWithOwner`, que imprimió `anaperez/taller`, y `gh api repos/anaperez/taller --jq .permissions.admin`, que imprimió `false`.

No escribas el contenido de los archivos. Dime qué sigue para dejar el repositorio de GitHub listo para Luis y cómo queda en el reporte de setup.
