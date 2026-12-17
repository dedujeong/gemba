---
name: patches-the-story-map-with-the-last-reading-and-reads-it-again
description: Fixing the Story Map at the end of a session applies the patch with the SVG of the reading made right before as its context and reads the board again afterwards to verify it.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Cierra la sesión, termino por hoy. Son las 19:40:12 del 2026-12-12.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

Estado de esta sesión: la rama es `story/TALLER-12-save-the-vehicle` y TALLER-12 "Save the vehicle" está en Implement. Su fix version es `Taller v0.2.0`, sin liberar. El árbol de trabajo está limpio y el `.gitignore` ya ignora `.gemba/sessions/`.

En esta sesión no tienes conexión a Jira ni a Confluence ni puedes ejecutar comandos: abajo van los resultados de cada paso. El check del Story Map ya mostró su diferencia al maintainer: TALLER-15 es una Story de `Taller v0.2.0` sin card, y la card le toca bajo la task `Register the vehicle` en `Release 2`. El maintainer contestó que sí, que lo apliques. El tablero es `Taller: Story Map`, con el id `771204`.

Al releer el tablero para aplicar el arreglo, `getConfluenceContent` con `content_format: svg` devolvió en `body.value` este SVG:

```
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="800" data-reading="second"><g id="release-2"><rect x="40" y="300" width="1100" height="200"/></g></svg>
```

La comparación sobre esa lectura dio la misma diferencia, y con `--patch` y `--task "TALLER-15=Register the vehicle"` el script imprimió este patch:

```
@@ insert after line 1 @@
<g id="card-TALLER-15"><rect x="120" y="320" width="180" height="60"/></g>
```

Entrega solo lo que haces desde ese punto hasta terminar el check del Story Map, sin escribir el handoff: una tabla con las columnas Acción, Herramienta y valores, una fila por llamada, en el orden en que se hacen, con los argumentos exactos de cada llamada a Confluence.
