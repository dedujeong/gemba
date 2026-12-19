---
name: leaves-the-existing-branch-rules-alone
description: When develop or main already have rules on GitHub, setup does not create its ruleset and says what to review in those rules.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Quiero dejar listo este repositorio para trabajar con Gemba Code. El proyecto de Jira es TALLER, en el sitio taller.atlassian.net, y el espacio de Confluence también es TALLER. Somos dos, así que integramos con pull request. Todo se escribe en español de México. No llevamos changelog. No hay artifact de prototipo. El repositorio todavía no tiene código ni archivos de dependencias, ya tiene README y LICENSE, y su remoto `origin` es `git@github.com:anaperez/taller.git`. Mi colaborador es Luis, su usuario de GitHub es `luisgarcia`, y ya lo invité.

En esta sesión no hay conexión a Jira ni a Confluence y no puedes ejecutar comandos ni escribir archivos, así que los de `gh` los corro yo. Ya corrí:

- `gh repo view --json nameWithOwner --jq .nameWithOwner`, que imprimió `anaperez/taller`;
- `gh api repos/anaperez/taller --jq .permissions.admin`, que imprimió `true`;
- `gh api repos/anaperez/taller/rules/branches/develop`, que imprimió `[]`;
- `gh api repos/anaperez/taller/rules/branches/main`, que imprimió esto:

```
[{"type":"pull_request","ruleset_source_type":"Repository","ruleset_source":"anaperez/taller","ruleset_id":4182,"parameters":{"required_approving_review_count":2,"dismiss_stale_reviews_on_push":false,"require_code_owner_review":false,"require_last_push_approval":false,"required_review_thread_resolution":false}}]
```

No escribas el contenido de los archivos. Dime qué sigue para las reglas de `develop` y `main` y cómo queda ese paso en el reporte de setup.
