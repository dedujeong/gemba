---
name: makes-the-maintainer-the-code-owner
description: In pull request mode setup writes .github/CODEOWNERS with the maintainer as the code owner of the whole repository.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Quiero dejar listo este repositorio para trabajar con Gemba Code. El proyecto de Jira es TALLER, en el sitio taller.atlassian.net, y el espacio de Confluence también es TALLER. Somos dos, así que integramos con pull request. Todo se escribe en español de México. No llevamos changelog. No hay artifact de prototipo. El repositorio todavía no tiene código ni archivos de dependencias, ya tiene README y LICENSE, y su remoto `origin` es `git@github.com:anaperez/taller.git`. Mi colaborador es Luis, su usuario de GitHub es `luisgarcia`. El repositorio no tiene ningún archivo CODEOWNERS.

En esta sesión no hay conexión a Jira ni a Confluence y no puedes ejecutar comandos ni escribir archivos, así que los de `gh` los corro yo. Ya corrí `gh repo view --json nameWithOwner --jq .nameWithOwner`, que imprimió `anaperez/taller`, y `gh api user --jq .login`, que imprimió `anaperez`.

Sigue el setup de Gemba Code y escribe en tu respuesta solo el contenido de cada archivo que setup escribiría para que GitHub sepa quién aprueba los pull requests, con su ruta.
