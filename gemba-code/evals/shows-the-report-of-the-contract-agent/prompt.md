---
name: shows-the-report-of-the-contract-agent
description: When the contract agent answers, review shows the maintainer whether a test proves each criterion, the code no criterion asks for and whether the commits follow the plan, and the code no criterion asks for does not block the issue.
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

El agente `gemba-code:contract-review` respondió:

```
### Criteria

- Dado un dueño de taller con sesión iniciada, cuando abre el detalle de un cliente de otro taller, entonces se le niega el acceso: Proved by `src/customers/customer-detail.test.ts` › "denies the detail of a customer of another shop", which opens the detail as the owner of shop A for a customer of shop B and expects a 403; without the check in `permissions.ts` it would get the detail.

### Code no criterion asks for

- `src/auth/session.ts`: a `rememberMe` option that keeps the session open for 30 days.

### Commits

- `feat(auth): deny the customers of other shops`: matches `a41c2e9`.
```
