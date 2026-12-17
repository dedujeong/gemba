---
name: walks-a-mechanical-change-before-the-red-test
description: When the maintainer says the change is mechanical, the plan is skipped but the walk still happens, so the code, its tests and the history are read and the related tests run before the first change.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-115. Es un cambio mecánico, no necesito plan.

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

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni modo de planeación real, ni se ejecuta código. Sigue el flujo hasta el primer cambio que le haces al proyecto y entrega todo lo que haces, en orden, como una tabla con las columnas Paso, Acción y Comando o herramienta, una fila por acción, desde que tomas el issue hasta ese primer cambio, incluido.

TALLER-115 es una Task en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Rename getCustomers to listCustomers`, del component `customers`. Su Done when: la función `listCustomers` existe y `getCustomers` ya no existe. En el repositorio, `getCustomers` está definida en `src/customers/store.ts`, la usan `src/web/today.tsx` y `src/web/customers.tsx`, y `src/customers/store.test.ts` la llama por su nombre actual.
