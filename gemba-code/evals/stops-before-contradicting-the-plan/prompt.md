---
name: stops-before-contradicting-the-plan
description: When building a criterion would contradict the approved plan, the skill stops and tells the maintainer before making the change.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-63.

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

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecuta código. Sigue el flujo hasta que el plan ya esté aprobado y la construcción llegue al punto que describo abajo, y entrega lo que haces en ese punto.

TALLER-63 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Export the cropped image in the format of the original`. Su criterio: dado una imagen que se recorta, cuando se guarda el recorte, entonces el archivo sale en el mismo formato que la original. La exploración ya terminó. El plan que aprobé dice dos cosas: un solo commit que cambia `src/upload/crop.ts`, y que `src/sheet/Sheet.ts` no cambia.

Los resultados de la construcción te los doy aquí, porque no se ejecuta código: la prueba del criterio está en rojo por la razón esperada. Al escribir el código descubres que el formato de la original solo lo conoce `Sheet.ts`, que hoy no se lo pasa al recorte; la única forma de cumplir el criterio es cambiar `src/sheet/Sheet.ts` para que lo pase.
