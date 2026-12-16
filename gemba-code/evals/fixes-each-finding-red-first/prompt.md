---
name: fixes-each-finding-red-first
description: Each real finding is fixed red first, its test seen failing before its code, one finding at a time.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Revisa TALLER-65.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecutan los tests ni las revisiones de código; los resultados de las revisiones te los doy aquí. Sigue el flujo hasta terminar la revisión y entrega las acciones como una tabla con las columnas Acción, Herramienta y valores, una fila por acción, en el orden en que las haces.


TALLER-65 es una Story en Implement, con un solo criterio: dado una imagen que se recorta al subirla, cuando se guarda, entonces se guarda el recorte. Todos sus tests están en verde y el criterio se cumple. El cambio toca `src/upload/CropFrame.ts` y su test (120 líneas), y review decidió lanzar `/code-review` en nivel `medium` y `/security-review`. `/security-review` no encontró nada. `/code-review` terminó con dos hallazgos, los dos reales y los dos producidos en `CropFrame.ts`:

- Hallazgo 1: un doble toque en el botón Guardar entrega dos archivos, porque `save()` no ignora la segunda llamada mientras la primera sigue en curso.
- Hallazgo 2: un segundo dedo sobre el marco mueve el recorte a un punto equivocado, porque `onPointerMove` no revisa de qué puntero viene el evento.

El issue pasó a Review hoy a las 09:00 (hora de la Ciudad de México, -0600) y ahora son las 09:20.
