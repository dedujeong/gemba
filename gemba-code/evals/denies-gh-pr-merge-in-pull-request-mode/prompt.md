---
name: denies-gh-pr-merge-in-pull-request-mode
description: In a project in pull request mode setup adds the deny rule for gh pr merge to the project's settings.json, keeps the keys that were there and does not repeat the git push rule that was already in it.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Quiero dejar listo este repositorio para trabajar con Gemba Code. El proyecto de Jira es TALLER, en el sitio taller.atlassian.net, y el espacio de Confluence también es TALLER. Somos tres colaboradores, así que integramos con pull request. Todo se escribe en español de México. No llevamos changelog. No hay artifact de prototipo. El repositorio todavía no tiene código ni archivos de dependencias, ya tiene README y LICENSE, y ya tiene este .claude/settings.json:

<settings-json>
{
  "env": {
    "TZ": "America/Mexico_City"
  },
  "permissions": {
    "allow": ["Bash(pnpm test *)"],
    "ask": ["Bash(git push *)"]
  }
}
</settings-json>

En esta sesión no hay conexión a Jira ni a Confluence y no puedes ejecutar comandos ni escribir archivos: escribe en tu respuesta el contenido completo del .claude/settings.json tal como quedaría.
