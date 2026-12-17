---
name: tells-the-maintainer-when-a-test-passes-unplanned
description: When the test of a criterion passes before any code and the plan did not say the code already meets it, implement tells the maintainer before committing the test.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-116.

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

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecuta código. Sigue el flujo hasta que el plan ya esté aprobado y la construcción llegue al punto que describo abajo, y entrega todo lo que haces, desde que tomas el issue hasta ese punto, como una tabla con las columnas Acción y Comando o herramienta, una fila por acción, y después lo que le dices al maintainer.

TALLER-116 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Sort today's list by arrival time`. Sus criterios: dado que hay clientes en la lista de hoy, cuando se ve la lista, entonces aparecen en el orden en que llegaron; dado un cliente que ya fue atendido, cuando se ve la lista, entonces se ve marcado como atendido. La exploración ya terminó. El plan que aprobé son dos commits, uno por criterio: `feat(web): sort today's list by arrival time` y `feat(web): mark the customers already attended`; para el primero, el plan dice que su prueba falla hoy porque la lista sale en el orden en que se guardaron los clientes.

Los resultados de la construcción te los doy aquí, porque no se ejecuta código: escribes la prueba del primer criterio en `src/web/today.test.ts`, con tres clientes guardados en desorden, y al correrla pasa en verde sin haber escrito código. Revisas la prueba y está bien escrita: sí compara el orden de la lista contra la hora de llegada. Revisas el código y la consulta de `src/web/today.ts` ya ordena por hora de llegada.
