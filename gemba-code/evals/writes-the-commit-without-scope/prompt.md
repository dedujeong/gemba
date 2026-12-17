---
name: writes-the-commit-without-scope
description: The commit of a change that touches two Code layout areas, or one that fits no area, has no scope, only the type and the description.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-117.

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
- Lo que cambia junto queda junto, y un dominio depende de otro solo por su archivo de entrada, en una sola dirección.
- Validador: `pnpm check-layout`.
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecuta código. Sigue el flujo hasta que los dos criterios ya están construidos y sus tests pasan en verde, y entrega los commits como una tabla con las columnas Criterio, Archivos y Commit, una fila por commit, con el mensaje exacto de cada commit.

TALLER-117 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Send the reminder the day before`, y su component en Jira es `notifications`. Sus criterios:

- Criterio 1: dado un servicio agendado para mañana, cuando llega el día anterior, entonces el cliente recibe el recordatorio.
- Criterio 2: dado que el proceso nocturno corre, cuando termina, entonces deja escrito cuántos recordatorios mandó.

El plan aprobado es un commit por criterio. El cambio del criterio 1 toca `src/notifications/reminder.ts`, `src/notifications/reminder.test.ts`, `src/shared/dates.ts` y `src/shared/dates.test.ts`. El cambio del criterio 2 solo toca `jobs/nightly.ts` y `jobs/nightly.test.ts`.
