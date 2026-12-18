---
name: does-not-cancel-when-the-branch-deletion-is-declined
description: When the maintainer declines the hook's question before the forced deletion of the branch, the issue is not cancelled, no time or comment is left, and the response says so.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Cancela TALLER-44: el cliente decidió que ya no quiere exportar sus facturas.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

En esta sesión no hay conexión a Jira ni cambios reales de git. Sigue el flujo hasta terminar y entrega las acciones como una tabla con las columnas Acción, Herramienta y valores, una fila por acción, en el orden en que se hacen.

TALLER-44 es una Story en Implement, con la rama `story/TALLER-44-export-invoices-as-csv`, que tiene dos commits que no están en develop. Entró a Implement hoy a las 15:00 (hora de la Ciudad de México, -0600) y ahora son las 15:40.

Cuando ejecutes `git branch -D story/TALLER-44-export-invoices-as-csv`, el hook del plugin le pregunta al maintainer y el maintainer lo rechaza: la rama no se borra.
