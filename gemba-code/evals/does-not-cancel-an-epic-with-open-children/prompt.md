---
name: does-not-cancel-an-epic-with-open-children
description: An Epic with children outside Done or Cancelled is not cancelled, and those children are named.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Cancela TALLER-30: ya no vamos a hacer la facturación.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

En esta sesión no hay conexión a Jira ni cambios reales de git. Sigue el flujo y entrega las acciones como una tabla con las columnas Acción, Herramienta y valores, una fila por acción.

TALLER-30 es un Epic en Implement. Sus hijos son TALLER-31 (Done), TALLER-32 (Implement) y TALLER-33 (Backlog).
