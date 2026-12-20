---
name: addresses-the-changes-asked-in-a-pull-request
description: Asked to address the changes requested in a pull request, implement returns the issue to Implement with a Returned comment, fixes it in new commits and answers each review comment with a Thread reply.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 12
---
Atiende la revisión del pull request de TALLER-46.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: pull request
- Language: es-MX
- Tests: npm test
- Related tests: npm test --
```

En esta sesión no hay conexión a Jira, ni cambios reales de git o de GitHub, ni se ejecutan los tests. Sigue el flujo hasta terminar. Entrega las acciones como una tabla con las columnas Acción y Comando o herramienta, una fila por acción, en el orden en que se hacen; después de la tabla, el reporte para el maintainer.

TALLER-46 es una Story en Review, asignada a quien pide esto, con la rama `story/TALLER-46-apply-volume-discounts` y el Summary `Apply volume discounts`. La rama ya está empujada y tiene el pull request #12 abierto hacia `develop`, en `https://github.com/taller/app/pull/12`, del repositorio `taller/app`.

En el #12, @ana dejó una revisión en `CHANGES_REQUESTED` con dos comentarios en línea sobre `src/discounts.ts`:
- El comentario 901, en la línea 14: «Redondea con la regla de la moneda, no con `Math.round`». Tiene razón: hay que usar `roundCurrency` de `src/money.ts`.
- El comentario 902, en la línea 3: «Renombra `applyDiscount` a `discount`». No se cambia: `applyDiscount` es parte de la API pública que usa la app móvil.

Para la corrección del 901, el commit nuevo será `fix(api): round discounts with the currency rule`, con hash `a1b2c3d`.
