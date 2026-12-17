---
name: puts-the-findings-and-the-uncovered-file-in-the-pull-request
description: In pull request mode, the body of the pull request carries, under For the maintainer's decision, the new file the layout does not cover with the Code layout line proposed for it and the findings of the code reviews with what was done with each.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Revisa TALLER-123.

El CLAUDE.md del proyecto tiene este contenido:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: pull request
- Language: es-MX
- Tests: npx vitest run
- Related tests: npx vitest related --run {files}

## Code layout

- `orders`, domain, `src/orders/`.
- `customers`, domain, `src/customers/`.
- `shared`, technical, `src/shared/`.
- Lo que cambia junto queda junto, y un dominio depende de otro solo por su archivo de entrada, en una sola dirección.
- Validador: `pnpm check-layout`.
```

En esta sesión no hay conexión a Jira, ni cambios reales de git o de GitHub, ni se ejecutan los tests, el validador, las revisiones de código ni /simplify; los resultados te los doy aquí. Sigue el flujo hasta terminar. Entrega las acciones como una tabla con las columnas Acción y Comando o herramienta, una fila por acción, en el orden en que se hacen; después de la tabla, muestra el cuerpo del pull request tal como quedaría.

TALLER-123 es una Story en Implement, con la rama `story/TALLER-123-save-the-phone-without-spaces` y el Summary `Save the phone without spaces`. Su único criterio: dado un cliente, cuando se guarda su teléfono, entonces se guarda sin espacios. Los tests del cambio y el validador pasan, y el criterio se cumple: lo muestra `src/customers/phone.test.ts`. El plan aprobado es un solo commit, `feat(customers): save the phone without spaces`, y el `git log` de la rama tiene exactamente ese commit, todavía sin empujar.

El resultado de `git diff --name-status --diff-filter=AR develop...story/TALLER-123-save-the-phone-without-spaces` es:

```
A	src/customers/phone.ts
A	src/customers/phone.test.ts
A	scripts/backfill-phones.sh
```

El cambio son 96 líneas, `origin/HEAD` existe, y review lanzó `/code-review` en nivel `medium` y `/security-review`. Terminaron con estos hallazgos:

- Hallazgo 1 (`/code-review`): `normalizePhone` en `src/customers/phone.ts` línea 22 lanza una excepción cuando el teléfono es `null`; el formulario manda `null` si el campo está vacío. Es real: se reproduce con `normalizePhone(null)`. Su causa está en `normalizePhone`, que no contempla el valor vacío. Ya quedó corregido ahí, con su test en rojo primero, plegado en el commit de la rama.
- Hallazgo 2 (`/security-review`): la expresión regular de la línea 14 podría tardar demasiado con una cadena larguísima. Revisaste la expresión y no tiene repeticiones anidadas: se ejecuta en tiempo lineal, así que no es real.

Después `/simplify` no cambió nada y la suite completa pasó en verde.
