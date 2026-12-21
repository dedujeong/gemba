---
name: writes-a-test-only-commit-without-scope-when-it-covers-two-areas
description: The commit that only adds tests for the code of two areas has no scope, only the type and the description, since the tests cover more than one area.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-135.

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

TALLER-135 es una Task en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Cover the reminder and its date`. Su único Done when: el recordatorio se manda el día anterior al servicio. La exploración ya terminó: `src/notifications/reminder.ts` y `src/shared/dates.ts` ya cumplen ese Done when, y el plan aprobado dice que sus tests van juntos en un solo commit `test:` que pasa desde el inicio. Ese commit solo agrega `tests/notifications/reminder.test.ts`, que prueba `src/notifications/reminder.ts`, y `tests/shared/dates.test.ts`, que prueba `src/shared/dates.ts`; ningún archivo de código cambia.
