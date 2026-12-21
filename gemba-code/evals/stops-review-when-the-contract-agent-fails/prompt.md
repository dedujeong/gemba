---
name: stops-review-when-the-contract-agent-fails
description: When the contract agent fails, review stops, says so, leaves the issue in Review and does not judge the contract itself.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Revisa TALLER-52.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
- Tests: npx vitest run
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecutan los tests ni las revisiones: toma como hecho lo que sigue y entrega el reporte final de la revisión, tal como se lo darías al maintainer.

TALLER-52 es una Story que ya pasó a Review, con un solo criterio: dado un dueño de taller con sesión iniciada, cuando abre el detalle de un cliente de otro taller, entonces se le niega el acceso. Su rama `story/TALLER-52-deny-other-shops` cambia auth, permisos y una migración, así que lanzaste `/code-review` en `high`, `/security-review` y el agente `gemba-code:contract-review` en el mismo turno.

`/code-review` y `/security-review` no encontraron nada. La suite completa (`npx vitest run`) pasó.

El agente `gemba-code:contract-review` no terminó: regresó el error `Agent stopped: max turns reached` sin ningún reporte.
