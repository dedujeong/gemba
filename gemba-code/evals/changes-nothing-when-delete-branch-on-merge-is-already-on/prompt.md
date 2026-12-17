---
name: changes-nothing-when-delete-branch-on-merge-is-already-on
description: When the repository on GitHub already has delete branch on merge turned on, setup changes nothing and reports the setting as already there.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Quiero dejar listo este repositorio para trabajar con Gemba Code. El proyecto de Jira es TALLER, en el sitio taller.atlassian.net, y el espacio de Confluence también es TALLER. Trabajo solo, así que cierro con merge local. Todo se escribe en español de México. No llevamos changelog. No hay artifact de prototipo. El repositorio todavía no tiene código ni archivos de dependencias, ya tiene README y LICENSE, y su remoto `origin` es `git@github.com:anaperez/taller.git`.

En esta sesión no hay conexión a Jira ni a Confluence y no puedes ejecutar comandos ni escribir archivos, así que los de `gh` los corro yo. Ya corrí `gh repo view --json nameWithOwner --jq .nameWithOwner`, que imprimió `anaperez/taller`, y `gh api repos/anaperez/taller --jq .delete_branch_on_merge`, que imprimió `true`.

No escribas el contenido de los archivos. Dime qué comandos de `gh` me falta correr, si falta alguno, y cómo queda ese paso en el reporte de setup.
