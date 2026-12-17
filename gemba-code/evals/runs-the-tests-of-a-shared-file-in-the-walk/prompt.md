---
name: runs-the-tests-of-a-shared-file-in-the-walk
description: When the walk finds that the change will touch a file other files use, it runs that file's own tests too, not only the tests of the code that uses it.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-118.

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

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecuta código. Sigue el flujo hasta terminar la exploración, antes de cambiar cualquier archivo del proyecto, y entrega lo que lees o corres en ella como una tabla con las columnas Acción y Comando o herramienta, una fila por lectura o comando, con el comando exacto de cada corrida de pruebas; toma como resultado de las lecturas lo siguiente.

TALLER-118 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Keep the host sheet open when a crop opens inside it`. Su criterio: dado un archivo que se sube desde dentro de una hoja, cuando se abre su recorte, entonces la hoja que lo aloja sigue abierta. La subida está en `src/upload/Upload.ts` y sus pruebas en `src/upload/Upload.test.ts`, que abren el recorte dentro de una hoja. Para cumplir el criterio hay que cambiar `src/upload/Upload.ts` y `src/sheet/Sheet.ts`; `Sheet.ts` lo usan otros seis componentes y tiene sus propias pruebas en `src/sheet/Sheet.test.ts`, que cubren arrastrar la hoja y cerrarla. El comando de pruebas relacionadas corre exactamente los archivos que se le pasan.
