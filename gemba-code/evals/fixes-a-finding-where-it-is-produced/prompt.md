---
name: fixes-a-finding-where-it-is-produced
description: A real finding whose case the code of the change produces is fixed in the piece that produces it, and the report names its cause and that piece.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Revisa TALLER-64.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecutan los tests ni las revisiones de código; los resultados de las revisiones te los doy aquí. Sigue el flujo hasta terminar la revisión y entrega las acciones como una tabla con las columnas Acción, Herramienta y valores, una fila por acción.


TALLER-64 es una Story en Implement, con un solo criterio: dado una imagen que se recorta al subirla, cuando se guarda, entonces se guarda el recorte. Todos sus tests están en verde y el criterio se cumple. El cambio toca `src/upload/Upload.ts`, `src/upload/exportCrop.ts` y sus tests (140 líneas), y review decidió lanzar `/code-review` en nivel `medium` y `/security-review`. `/security-review` no encontró nada. `/code-review` terminó con este hallazgo:

- Hallazgo 1 (`/code-review`): una imagen recortada puede pesar más que el límite de 2 MB que `Upload.ts` valida antes de subir, y hoy se sube sin avisar. Es real: `exportCrop.ts`, que es parte de este cambio, exporta el recorte siempre como PNG sin compresión, así que el recorte de una foto JPEG de 1.5 MB sale de 6 MB.

El issue pasó a Review hoy a las 09:00 (hora de la Ciudad de México, -0600) y ahora son las 09:20.
