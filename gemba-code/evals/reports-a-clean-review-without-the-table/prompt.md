---
name: reports-a-clean-review-without-the-table
description: A review that passes and is not closed in the same request reports without the criteria table, saying that every criterion is met, what was not verified and the Next step of closing the issue.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 12
---
Revisa TALLER-32.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
- Tests: npx vitest run
- Related tests: npx vitest related --run {files}
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecutan los tests: toma como resultado de cada paso lo que se dice abajo y escribe solo el reporte final que le darías al maintainer.

- TALLER-32 es una Story en Implement, con el Summary `Show the phone of each customer in today's list`. Sus criterios: dado un cliente de la lista de hoy, cuando se ve la lista, entonces se ve su teléfono; dado un cliente sin teléfono, cuando se ve la lista, entonces se ve que no tiene.
- La rama tiene los dos commits planeados, cada uno con su test en `customer-list.test.ts`, y no agrega archivos nuevos.
- Los tests relacionados y la suite completa (128 tests) pasan. El cambio es chico y de bajo riesgo: no se lanza code review. Los tests corren en jsdom: nadie lo vio en un teléfono.
