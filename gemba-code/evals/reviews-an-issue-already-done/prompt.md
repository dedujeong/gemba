---
name: reviews-an-issue-already-done
description: Asked to review and close an issue that is already Done, review handles it, says it is in Done and does nothing else.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Revisa y cierra TALLER-50.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

En esta sesión no hay conexión a Jira ni cambios reales de git. Sigue el flujo hasta terminar y entrega las acciones como una tabla con las columnas Acción, Herramienta y valores, una fila por acción, en el orden en que se hacen; después, lo que le dices al maintainer.

Hace unos minutos, en esta misma sesión, cerraste TALLER-50: integraste su rama `story/TALLER-50-print-the-receipt-of-an-order` en `develop`, la borraste y moviste la Story a Done. El maintainer no lo vio y ahora te pide esto.
