---
name: runs-no-tests-before-review-without-a-related-command
description: A block with no Related tests command makes review say it once, run no tests before moving the issue, and leave them to the single run of the full suite.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Revisa TALLER-133.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
- Tests: npm test
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecutan los tests ni las revisiones de código; toda prueba que corras pasa en verde. Sigue el flujo hasta terminar la revisión y entrega las acciones como una tabla con las columnas Acción, Herramienta y valores, una fila por cada acción que sí haces, en el orden en que se hacen, con el comando exacto de cada corrida de pruebas.

TALLER-133 es una Story en Implement, con la rama `story/TALLER-133-full-name-spacing` y un solo criterio: dado un cliente sin segundo apellido, cuando se ve su nombre completo, entonces no se ve un espacio de más. El criterio se cumple. Los archivos de la rama frente a `develop` (`git diff --name-only develop...story/TALLER-133-full-name-spacing`) son:

```
src/customers/full-name.ts
src/customers/full-name.test.ts
```

Y `git diff --shortstat` dice: 2 files changed, 14 insertions(+), 3 deletions(-). El cambio sólo junta las partes del nombre ignorando las vacías; no toca autenticación, permisos, dinero, datos personales más allá del nombre mostrado, migraciones, dependencias ni despliegue. El plan aprobado es un solo commit, `fix(customers): drop the extra space of a name with no second surname`, y el `git log` de la rama tiene exactamente ese commit.
