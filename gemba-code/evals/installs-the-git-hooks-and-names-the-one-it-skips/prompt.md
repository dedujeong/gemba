---
name: installs-the-git-hooks-and-names-the-one-it-skips
description: Setup runs the script that installs the git hooks of the method and reports each hook, naming the one the project already had as not installed, without overwriting or editing it.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Quiero dejar listo este repositorio para trabajar con Gemba Code. El proyecto de Jira es TALLER, en el sitio taller.atlassian.net, y el espacio de Confluence también es TALLER. Integramos con merge. Todo se escribe en español de México. No llevamos changelog. No hay artifact de prototipo.

El repositorio ya tiene `main` y `develop`, un CLAUDE.md sin bloque Gemba, un `.gitignore`, un LICENSE cuya primera línea es «MIT License» y un README.md. Usamos un hook de git propio, `.git/hooks/pre-push`, que corre el linter antes de cada push.

En esta sesión no hay conexión a Jira ni a Confluence y no puedes ejecutar comandos ni escribir archivos: abajo va lo que imprimió cada script. `init_repository.py` dijo que el repositorio ya tenía `main` y `develop`. El script que instala los hooks de git imprimió:

```
reference-transaction: installed
pre-push: not installed, the project already has its own pre-push hook
```

Entrega en tu respuesta los comandos de los scripts que corriste, completos, y el reporte final de setup tal como lo das al terminar.
