---
name: closes-with-the-report-of-the-template
description: Reviewing and closing an issue in one request ends with the report of the shared template, with the criteria table, Checks, Close and the Next step in one line, in that order.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 12
---
Revisa y cierra TALLER-32.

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
- La rama `story/TALLER-32-show-the-phone-of-each-customer-in-today-s-list` tiene los dos commits planeados, `feat(web): show the phone of each customer in today's list` y `feat(web): show when a customer has no phone`, cada uno con su test: `customer-list.test.ts` cubre los dos criterios. No agrega archivos nuevos.
- Los tests relacionados y la suite completa (128 tests) pasan. El cambio es chico y de bajo riesgo: no se lanza code review. Los tests corren en jsdom: nadie lo vio en un teléfono.
- El merge en `develop` es `a1b2c3d`, se empujó, y la rama se borró. Se registraron 40m de Implement y 5m de Review, y la Story quedó en Done.
- La siguiente issue de la versión es TALLER-33 `List the customers due tomorrow`.
