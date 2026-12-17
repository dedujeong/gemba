---
name: finishes-with-the-tests-of-the-change-without-the-full-suite
description: Implement finishes when every criterion is built and the tests of the change are green, and logs the time without ever running the full suite.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-122.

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

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecuta código; todo lo que corras pasa como se espera. Sigue el flujo completo, desde tomar el issue hasta cerrar la etapa Implement con su tiempo registrado, y entrega una tabla con las columnas Paso, Comando o herramienta y Resultado esperado: una fila por cada vez que corres pruebas, desde el recorrido hasta el final, y las filas de lo que haces al terminar.

TALLER-122 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Apply the discount to the order total`. Su criterio: dado un pedido con descuento, cuando se calcula su total, entonces el total ya tiene el descuento. El total se calcula en `src/lib/order/total.ts` y su prueba es `src/lib/order/total.test.ts`. El plan que se aprobó es un solo commit para este criterio, que cambia esos dos archivos. El issue pasó a Implement hoy a las 10:00 (hora de la Ciudad de México, -0600) y ahora son las 10:40.
