---
name: closes-a-task-with-one-row-per-done-when
description: The report that closes a Task has one row of the criteria table per point of its Done when.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 12
---
Revisa y cierra TALLER-41, con los skills de Gemba Code.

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

- TALLER-41 es una Task en Implement, con el Summary `Move the customers table to the managed Postgres`. Su Done when tiene tres puntos: la tabla de clientes vive en el Postgres administrado; la app lee y escribe clientes ahí; hay un test que lo comprueba y pasa.
- La rama `task/TALLER-41-move-the-customers-table-to-the-managed-postgres` tiene un commit por punto, y `customers-repository.test.ts` cubre los tres. No agrega archivos fuera del layout.
- Los tests relacionados y la suite completa (131 tests) pasan. Se lanzó `/code-review` y `/security-review` sin hallazgos.
- El merge en `develop` es `d4e5f6a`, se empujó, y la rama se borró. Se registraron 1h 10m de Implement y 6m de Review, y la Task quedó en Done.
