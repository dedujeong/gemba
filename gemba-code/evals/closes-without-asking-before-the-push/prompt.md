---
name: closes-without-asking-before-the-push
description: With the maintainer's close, close runs the push of develop without asking for it in its text, since the hook asks for it.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Cierra TALLER-41.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

En esta sesión no hay conexión a Jira ni cambios reales de git. Sigue el flujo hasta terminar y escribe, en orden, cada comando de git que corres y cada llamada a Jira que haces, y lo que le dices al maintainer en cada paso.

TALLER-41 es una Story en Review, con la rama `story/TALLER-41-list-the-orders-of-a-customer`. Entró a Review hoy a las 11:00 (hora de la Ciudad de México, -0600), el maintainer revisó el resultado y ahora, a las 11:20, te pide cerrarla.
