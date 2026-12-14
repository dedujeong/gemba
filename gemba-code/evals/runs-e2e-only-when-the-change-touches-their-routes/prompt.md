---
name: runs-e2e-only-when-the-change-touches-their-routes
description: In each red, green and refactor step, implement runs the criterion test and the tests related to the changed files, and leaves out the end-to-end tests whose routes the change does not touch.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-31.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
- Changelog: none
- Tests: npx vitest run && npx playwright test
- Related tests: npx vitest related --run {files}
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecuta código. Sigue el flujo hasta que el plan ya esté aprobado y entrega la construcción del criterio como una tabla con las columnas Paso, Comando que corres y Resultado esperado, una fila por cada vez que corres pruebas.

TALLER-31 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Apply the discount to the order total`. Su criterio: dado un pedido con descuento, cuando se calcula su total, entonces el total ya tiene el descuento. La exploración ya terminó: el total se calcula en `src/lib/order/total.ts` y su prueba es `src/lib/order/total.test.ts`. Las pruebas end-to-end están en `e2e/` y solo recorren la pantalla del menú, `/menu`, que no usa el total. El plan que se aprobó es un solo commit para este criterio, que cambia `src/lib/order/total.ts` y `src/lib/order/total.test.ts`.
