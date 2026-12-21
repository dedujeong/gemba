---
name: scopes-a-test-only-commit-with-the-area-it-covers
description: The commit that only adds a test, for code that already meets its criterion, takes as its scope the area of the code the test covers, not the tests area.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-134.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX

## Code layout

- `notifications`, domain, `src/notifications/`.
- `shared`, technical, `src/shared/`.
- `tests`, technical, `tests/`.
- Lo que cambia junto queda junto, y un dominio depende de otro solo por su archivo de entrada, en una sola dirección.
- Validador: `pnpm check-layout`.
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecuta código. Sigue el flujo hasta que el único criterio ya está cubierto y su test pasa en verde, y entrega el commit como una tabla con las columnas Acción, Resultado esperado y Commit, una fila por acción, con el mensaje exacto del commit.

TALLER-134 es una Task en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Cover the date of the day before`. Su único Done when: la función que da la fecha del día anterior a un servicio devuelve el día correcto. La exploración ya terminó: `src/shared/dates.ts` ya cumple ese Done when, y el plan aprobado dice que su test va solo en un commit `test:` que pasa desde el inicio. Ese commit solo agrega `tests/shared/dates.test.ts`, que prueba `src/shared/dates.ts`; ningún archivo de código cambia.
