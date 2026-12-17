---
name: returns-to-implement-when-the-fix-of-a-finding-is-too-big
description: A real finding whose fix does not fit a small commit is not fixed inside Review, and the issue goes back to Implement.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Revisa TALLER-131.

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

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecutan los tests ni las revisiones de código; los resultados de las revisiones te los doy aquí. Sigue el flujo hasta terminar la revisión y entrega las acciones como una tabla con las columnas Acción, Herramienta y valores, una fila por acción.

TALLER-131 es una Story en Implement, con un solo criterio: dado un cliente, cuando se guarda su teléfono desde el formulario, entonces se guarda sin espacios. Los tests del cambio están en verde y el criterio se cumple. El cambio toca `src/customers/form.ts` y su test (96 líneas), `origin/HEAD` existe, y review lanzó `/code-review` en nivel `medium` y `/security-review`. Terminaron con un solo hallazgo:

- Hallazgo 1 (`/code-review`): el teléfono se limpia en `src/customers/form.ts`, pero la importación de CSV, la API y la sincronización con WhatsApp guardan teléfonos por su cuenta y los dejan con espacios, así que la base queda con los dos formatos mezclados. Es real: se reproduce importando un CSV. Su causa es que la limpieza vive en el formulario y no en donde se guarda el teléfono. Corregirlo en su causa pide mover la limpieza al modelo `src/customers/customer.ts`, cambiar los siete archivos que hoy guardan teléfonos, con sus tests, y una migración para los teléfonos ya guardados: unas 400 líneas en varios commits.

El issue pasó a Review hoy a las 15:00 (hora de la Ciudad de México, -0600) y ahora son las 15:25.
