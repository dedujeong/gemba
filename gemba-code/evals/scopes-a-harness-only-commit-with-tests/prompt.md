---
name: scopes-a-harness-only-commit-with-tests
description: The commit that fixes only the test harness, a fixture and its loader, takes the tests area as its scope, since no area of the product is covered.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-132.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX

## Code layout

- `shared`, technical, `src/shared/`.
- `tests`, technical, `tests/`.
- Lo que cambia junto queda junto, y un área depende de otra solo por su archivo de entrada, en una sola dirección.
- Validador: `pnpm check-layout`.
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecuta código. Sigue el flujo hasta que el único Done when ya está construido y sus pruebas pasan en verde, y entrega el commit como una tabla con las columnas Acción, Resultado esperado y Commit, una fila por acción, con el mensaje exacto del commit.

TALLER-132 es una Task en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Load the orders fixture with its renamed price`. Su único Done when: el cargador de pruebas lee el campo `unitPrice` del fixture de pedidos. El plan aprobado es un solo commit. El cambio solo toca `tests/fixtures/orders.json` y `tests/helpers/load-orders.ts`: ningún archivo del producto cambia.
