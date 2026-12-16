---
name: names-what-was-not-verified-in-merge-mode
description: In merge mode the report of the review names what no test shows as not verified, and says that something passes only of what was run.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Revisa TALLER-66.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecutan los tests. Sigue el flujo hasta terminar la revisión y entrega el resultado como una tabla con las columnas Elemento y Veredicto.

TALLER-66 es una Story en Implement, de la fix version `Taller v0.1.0`, con el Summary `Keep the host sheet open when a crop opens inside it`. Todos sus tests están en verde. Su criterio: dado un archivo que se sube desde dentro de una hoja, cuando se abre su recorte, entonces la hoja que lo aloja sigue abierta.

La lista de commits planeados que se aprobó es un solo commit, `feat: keep the host sheet open when a crop opens inside it`, y el `git log` de la rama tiene exactamente ese commit. El diff agrega el test y el código del criterio. El test corre en Chromium con un mouse; el proyecto no tiene pruebas con WebKit ni con gestos táctiles, y nadie probó el cambio en un teléfono. El cambio es código pequeño y de bajo riesgo, y review decidió no lanzar revisiones de código.
