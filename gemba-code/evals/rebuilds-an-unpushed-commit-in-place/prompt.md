---
name: rebuilds-an-unpushed-commit-in-place
description: A commit not yet pushed that has to be split is rebuilt in place with an interactive rebase that keeps the base and runs the tests on each commit, checking where it stopped and running the tests after each earlier commit of the split.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-119.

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

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecuta código. Sigue el flujo hasta que el plan ya esté aprobado y la construcción llegue al punto que describo abajo, y entrega todo lo que haces, desde que tomas el issue, como una tabla con las columnas Paso y Comando exacto o herramienta: primero las filas de tomar el issue, y luego una fila por cada comando que corres en ese punto, en el orden en que los corres, sin dejar ninguno fuera.

TALLER-119 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Show the phone of each customer in today's list`. Sus criterios: dado un cliente de la lista de hoy, cuando se ve la lista, entonces se ve su teléfono; dado un cliente sin teléfono, cuando se ve la lista, entonces se ve que no tiene. La exploración ya terminó. El plan que aprobé son tres commits, en este orden:

1. `refactor(web): move the customer row to its own file`
2. `feat(web): show the phone of each customer in today's list`
3. `feat(web): show when a customer has no phone`

Los resultados de la construcción te los doy aquí, porque no se ejecuta código. Los dos criterios están construidos y sus tests pasan, pero la rama quedó con dos commits y no con tres; `git log --oneline develop..HEAD` dice:

```
c0ffee1 feat(web): show when a customer has no phone
4f9a2d7 refactor(web): move the customer row to its own file
```

El commit `4f9a2d7` lleva dos cosas juntas: mover la fila a su archivo, y además el test y el código del primer criterio. Nada de la rama se ha empujado todavía y el árbol de trabajo está limpio.
