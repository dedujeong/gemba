---
name: plans-a-test-for-a-criterion-already-met
description: When the walk finds a criterion the code already meets, the plan says so and gives its test its own test commit, which passes from the start.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-22.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
- Tests: npm test
- Related tests: npm test --

```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni modo de planeación real. Sigue el flujo hasta el punto en que presentas el plan y escribe ahí el plan: sus commits en orden, con el mensaje de cada uno.

TALLER-22 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Sort today's list by arrival time`. Sus criterios: dado que hay clientes en la lista de hoy, cuando se ve la lista, entonces aparecen en el orden en que llegaron; dado un cliente que ya fue atendido, cuando se ve la lista, entonces se ve marcado como atendido. La exploración del código ya terminó: la consulta de la lista ya ordena por hora de llegada desde un cambio anterior, aunque ningún test lo cubre; la lista no sabe hoy si un cliente fue atendido.
