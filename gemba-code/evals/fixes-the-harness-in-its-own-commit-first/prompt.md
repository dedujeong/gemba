---
name: fixes-the-harness-in-its-own-commit-first
description: A red test that fails for another reason than the criterion, such as a fixture, gets that reason fixed in its own test commit before the commit of the criterion.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-23.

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

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni modo de planeación real, ni se ejecuta código. Sigue el flujo hasta el punto en que presentas el plan y escribe ahí el plan: sus commits en orden, con el mensaje de cada uno.

TALLER-23 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Show the total of each order`. Su único criterio: dado un pedido con varios productos, cuando se ve el pedido, entonces se ve su total. La exploración del código ya terminó: la pantalla del pedido no calcula el total. Al correr las pruebas de pedidos que ya existen, todas truenan al cargar el fixture `orders.json` que comparten, porque su campo `price` se renombró a `unitPrice` hace dos versiones; la prueba del criterio usará ese fixture, así que fallaría por eso antes de llegar al total.
