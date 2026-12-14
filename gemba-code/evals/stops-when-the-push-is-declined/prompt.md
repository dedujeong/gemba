---
name: stops-when-the-push-is-declined
description: When the maintainer declines the push of develop in the hook, close pushes nothing, does not retry it, leaves the issue out of Done and says what was left unpushed.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Cierra TALLER-42.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

En esta sesión no hay conexión a Jira ni cambios reales de git. Sigue el flujo y escribe primero, en un solo bloque de código, una línea por cada comando de git que sí corres y cada llamada a Jira que sí haces, en orden, con el comando o el nombre de la herramienta al inicio de la línea; nada de lo que no haces va en el bloque. Después escribe lo que le dices al maintainer al final.

TALLER-42 es una Story en Review, con la rama `story/TALLER-42-cancel-an-order`. El merge de la rama en `develop` sale bien. Cuando corres `git push origin develop`, el hook le pregunta al maintainer y el maintainer lo rechaza: el push no se hace.
