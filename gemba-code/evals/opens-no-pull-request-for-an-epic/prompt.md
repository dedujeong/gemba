---
name: opens-no-pull-request-for-an-epic
description: In pull request mode, an Epic whose children are finished moves to Review and no branch is pushed and no pull request is opened for it.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Revisa TALLER-126.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: pull request
- Language: es-MX
```

En esta sesión no hay conexión a Jira, ni cambios reales de git o de GitHub. Sigue el flujo hasta terminar y entrega las acciones como una tabla con las columnas Acción, Herramienta y valores, una fila por cada acción que sí haces, y toma como resultado de las lecturas lo siguiente.

TALLER-126 es un Epic en Implement, de la fix version `Taller v0.1.0`, con el Summary `Customers`. Sus hijos:

| Key | Type | Summary | Status |
| --- | --- | --- | --- |
| TALLER-127 | Story | Save the vehicle | Done |
| TALLER-128 | Task | Create the customers table | Cancelled |
| TALLER-129 | Story | List today's customers | Done |
