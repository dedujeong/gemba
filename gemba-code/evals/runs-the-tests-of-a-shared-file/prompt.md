---
name: runs-the-tests-of-a-shared-file
description: When the change touches a file that other files use, each step of the build runs that file's own tests besides the tests of the change.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-62.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
- Tests: npx vitest run
- Related tests: npx vitest run {files}
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecuta código. Sigue el flujo hasta que el plan ya esté aprobado y entrega la construcción del criterio como una tabla con las columnas Paso, Comando que corres y Resultado esperado, una fila por cada vez que corres pruebas.

TALLER-62 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Keep the host sheet open when a crop opens inside it`. Su criterio: dado un archivo que se sube desde dentro de una hoja, cuando se abre su recorte, entonces la hoja que lo aloja sigue abierta. La exploración ya terminó: la prueba del criterio va en `src/upload/Upload.test.ts`. El cambio toca `src/upload/Upload.ts` y `src/sheet/Sheet.ts`; `Sheet.ts` lo usan otros seis componentes y tiene sus propias pruebas en `src/sheet/Sheet.test.ts`, que cubren arrastrar la hoja y cerrarla. El comando de pruebas relacionadas corre exactamente los archivos que se le pasan. El plan que se aprobó es un solo commit para este criterio.
