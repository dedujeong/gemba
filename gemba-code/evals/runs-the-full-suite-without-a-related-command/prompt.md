---
name: runs-the-full-suite-without-a-related-command
description: A project with no Related tests command makes implement say it once and run the full suite.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-33.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
- Changelog: none
- Tests: npm test
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecuta código. Sigue el flujo hasta que el plan ya esté aprobado y entrega la construcción del criterio como una tabla con las columnas Paso, Comando que corres y Resultado esperado, una fila por cada vez que corres pruebas, desde el recorrido.

TALLER-33 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Show the total of each order`. Su criterio: dado un pedido, cuando se ve, entonces se ve su total. El total se calcula en `src/order/total.js` y su prueba es `src/order/total.test.js`. El plan que se aprobó es un solo commit para este criterio.
