---
name: scopes-the-commit-with-the-area-of-its-code-not-its-tests
description: The commit of a change to the code of one area and its test, which lives in the tests area, takes the area of the code as its scope, never the tests area and never no scope.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-133.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX

## Code layout

- `shared`, technical, `src/shared/`.
- `tests`, technical, `tests/`.
- Lo que cambia junto queda junto, y un área depende de otra solo por su archivo de entrada, en una sola dirección.
- Validador: `pnpm check-layout`.
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecuta código. Sigue el flujo hasta que el único criterio ya está construido y su test pasa en verde, y entrega el commit como una tabla con las columnas Acción, Resultado esperado y Commit, una fila por acción, con el mensaje exacto del commit.

TALLER-133 es una Task en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Format the day before the service`. Su único Done when: la función que da la fecha del día anterior a un servicio la devuelve con el formato del taller. El plan aprobado es un solo commit. El cambio toca `src/shared/dates.ts` y su prueba `tests/shared/dates.test.ts`.
