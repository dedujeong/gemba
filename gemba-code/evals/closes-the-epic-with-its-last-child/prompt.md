---
name: closes-the-epic-with-its-last-child
description: Closing the last open child of an Epic in Review runs the script of the plugin after the child reaches Done, and the Epic is moved with Move an issue as it prints.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Cierra TALLER-73.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

En esta sesión no hay conexión a Jira ni cambios reales de git. Sigue el flujo hasta terminar, con lo que eso mueva, y entrega las acciones como una tabla con las columnas Acción, Herramienta y valores, una fila por acción, en el orden en que se hacen.

TALLER-73 es una Story en Review, con la rama `story/TALLER-73-show-the-phone-of-each-customer`. Entró a Review hoy a las 15:00 (hora de la Ciudad de México, -0600), el maintainer revisó el resultado y ahora, a las 15:10, te pide cerrarla. Su parent es el Epic TALLER-70, que está en Review. Los otros hijos de TALLER-70 son TALLER-71, en Done, y TALLER-72, en Cancelled.
