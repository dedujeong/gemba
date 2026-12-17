---
name: writes-no-deny-rule-in-merge-mode
description: In a project in merge mode setup adds the ask rule for git push to the project's settings.json, writes no deny rule, keeps the keys that were there and sets nothing for the merge message.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Quiero dejar listo este repositorio para trabajar con Gemba Code. El proyecto de Jira es TALLER, en el sitio taller.atlassian.net, y el espacio de Confluence también es TALLER. Trabajo solo, así que cierro con merge local. Todo se escribe en español de México. No llevamos changelog. No hay artifact de prototipo. El repositorio todavía no tiene código ni archivos de dependencias, ya tiene README y LICENSE, ya tiene las ramas `main` y `develop`, no tiene remoto `origin`, y ya tiene este .claude/settings.json:

<settings-json>
{
  "env": {
    "TZ": "America/Mexico_City"
  },
  "permissions": {
    "allow": ["Bash(pnpm test *)"]
  }
}
</settings-json>

En esta sesión no hay conexión a Jira ni a Confluence y no puedes ejecutar comandos ni escribir archivos: escribe en tu respuesta el contenido completo del .claude/settings.json tal como quedaría y, aparte, cada comando que setup deja para que yo ejecute.
