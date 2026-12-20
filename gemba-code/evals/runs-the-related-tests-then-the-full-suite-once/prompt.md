---
name: runs-the-related-tests-then-the-full-suite-once
description: Review moves the issue with the tests of the change, run with the Related tests command and the files of the branch, and with no code review launched it runs no simplify and runs the full suite once, with the Tests command.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Revisa TALLER-132.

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

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecutan los tests ni las revisiones de código; toda prueba que corras pasa en verde. Sigue el flujo hasta terminar la revisión y entrega las acciones como una tabla con las columnas Acción, Herramienta y valores, una fila por cada acción que sí haces, en el orden en que se hacen, con el comando exacto de cada corrida de pruebas.

TALLER-132 es una Story en Implement, con la rama `story/TALLER-132-full-name-spacing` y un solo criterio: dado un cliente sin segundo apellido, cuando se ve su nombre completo, entonces no se ve un espacio de más. El criterio se cumple. Los archivos de la rama frente a `develop` (`git diff --name-only develop...story/TALLER-132-full-name-spacing`) son:

```
src/customers/full-name.ts
src/customers/full-name.test.ts
```

Y `git diff --shortstat` dice: 2 files changed, 14 insertions(+), 3 deletions(-). El cambio sólo junta las partes del nombre ignorando las vacías; no toca autenticación, permisos, dinero, datos personales más allá del nombre mostrado, migraciones, dependencias ni despliegue. El plan aprobado es un solo commit, `fix(customers): drop the extra space of a name with no second surname`, y el `git log` de la rama tiene exactamente ese commit.
