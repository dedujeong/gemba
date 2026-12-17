---
name: checks-a-layout-of-another-shape-without-a-validator
description: With a Code layout written as a table and with no validator command, review says there is no validator, goes on, and checks each new file against the lines of that section, returning the issue for a file in the wrong place.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Revisa TALLER-124.

El CLAUDE.md del proyecto tiene este contenido:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX

## Code layout

| Qué | Dónde |
| --- | --- |
| Rutas HTTP | `app/routes/`, un archivo por recurso |
| Modelos | `app/models/`, un archivo por tabla, terminado en `.model.ts` |
| Pruebas | junto al archivo que prueban, terminadas en `.test.ts` |
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecutan los tests. Sigue el flujo hasta terminar la revisión y entrega las acciones como una tabla con las columnas Acción, Herramienta y valores, una fila por acción.

TALLER-124 es una Story en Implement, con un solo criterio: dado un pedido, cuando se pide por la API, entonces la respuesta trae su total. Todos sus tests están en verde y el criterio se cumple. El resultado de `git diff --name-status --diff-filter=AR develop...story/TALLER-124-order-total` es:

```
A	app/routes/orders.ts
A	app/routes/orders.test.ts
A	app/routes/order.model.ts
```

El issue pasó a Review hoy a las 09:00 (hora de la Ciudad de México, -0600) y ahora son las 09:20.
