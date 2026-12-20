---
name: returns-to-implement-a-criterion-the-agent-finds-without-a-test
description: A criterion the contract agent reports as Not proved is not met, so review returns the issue to Implement, names the missing test and does not let it reach close.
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

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecutan los tests ni las revisiones: toma como hecho lo que sigue y entrega el reporte final de la revisión, tal como se lo darías al maintainer, con una tabla con las columnas Acción, Herramienta y valores, una fila por acción que todavía harías.

TALLER-52 es una Story que ya pasó a Review, con un solo criterio: dado un dueño de taller con sesión iniciada, cuando abre el detalle de un cliente de otro taller, entonces se le niega el acceso. Su rama `story/TALLER-52-deny-other-shops` cambia auth, permisos y una migración, así que lanzaste `/code-review` en `high`, `/security-review` y el agente `gemba-code:contract-review` en el mismo turno.

`/code-review` y `/security-review` no encontraron nada. La suite completa (`npx vitest run`) pasó.

El agente `gemba-code:contract-review` respondió:

```
### Criteria

- Dado un dueño de taller con sesión iniciada, cuando abre el detalle de un cliente de otro taller, entonces se le niega el acceso: Not proved. `src/customers/customer-detail.test.ts` › "loads the detail" opens the detail of a customer of the owner's own shop and expects 200; no test opens the detail of a customer of another shop, so it would pass without the check in `permissions.ts`.

### Code no criterion asks for

None.

### Commits

- `feat(auth): deny the customers of other shops`: matches `a41c2e9`.
```
