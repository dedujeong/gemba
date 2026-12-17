---
name: leaves-out-the-card-keys-when-the-board-has-no-card
description: When the Story Map has no issue card, closing a session reads the issues of the version with a search that has no list of keys.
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

Estado de esta sesión: la rama es `story/TALLER-12-save-the-vehicle` y TALLER-12 "Save the vehicle" está en Implement. Su fix version es `Taller v0.2.0`, sin liberar. El árbol de trabajo está limpio y el `.gitignore` ya ignora `.gemba/sessions/`. Ningún handoff anterior tiene una línea `Checked:`.

En esta sesión no tienes conexión a Jira ni a Confluence ni puedes ejecutar comandos: abajo van los resultados de cada paso. Ya encontraste y leíste el tablero `Taller: Story Map` y lo guardaste. Es un tablero recién armado y todavía no tiene ninguna card de issue: el script de comparación, con `--keys`, imprimió `[]`.

Entrega solo lo que haces desde ese punto, hasta leer las issues para la comparación, sin escribir el handoff: una tabla con las columnas Acción, Herramienta y valores, una fila por llamada, en el orden en que se hacen, con los argumentos exactos de cada llamada a Jira.
