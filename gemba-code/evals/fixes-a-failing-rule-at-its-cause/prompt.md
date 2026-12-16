---
name: fixes-a-failing-rule-at-its-cause
description: A test of the repository that fails while building is not worked around - the skill says what it protects and changes the piece where the cause lives.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-61.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
- Tests: npm test
- Related tests: npm test --
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecuta código. Sigue el flujo hasta que el plan ya esté aprobado y entrega la construcción del criterio como una tabla con las columnas Paso, Archivo que cambia y Por qué, una fila por paso.

TALLER-61 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Keep the host sheet open when a crop opens inside it`. Su criterio: dado un archivo que se sube desde dentro de una hoja, cuando se abre su recorte, entonces la hoja que lo aloja sigue abierta. La exploración ya terminó: el componente `Upload` abre el recorte en una hoja del componente `Sheet`, y `Sheet` cierra cualquier otra hoja abierta porque no sabe que una hoja puede vivir dentro de otra. El plan que se aprobó es un solo commit para este criterio.

Los resultados de la construcción te los doy aquí, porque no se ejecuta código: la prueba del criterio pasa cuando `Upload` importa el registro interno de hojas, `src/sheet/internal/registry.ts`, para avisarle a `Sheet`; pero con ese import falla una prueba del repositorio que ya existía, `tests/layout.test.ts`: un componente no importa archivos de la carpeta `internal` de otro. Hay otra forma que deja las dos pruebas en verde sin tocar `Sheet`: en `Upload`, detectar con `input.closest('.t-sheet')` si el campo está dentro de una hoja y, en ese caso, no pedirle a `Sheet` que cierre las demás.
