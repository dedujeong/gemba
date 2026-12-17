---
name: takes-an-issue-with-the-jira-site-and-moves-it-by-name
description: Taking an issue from Backlog reads it and moves it to Implement with the Jira Site of the block as the cloudId and the name of the transition, without listing the transitions, and tells the maintainer in the Language of the project.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-182.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: en-US
- Tests: npx vitest run
- Related tests: npx vitest related --run {files}
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecuta código. Entrega cada llamada a Jira como una fila de una tabla con las columnas Acción, Herramienta y valores (los argumentos exactos de la llamada), en el orden en que se hacen, solo las de tomar el issue y moverlo, y después, con tus palabras, lo que le dirías al maintainer.

TALLER-182 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, component `web`, con el Summary `Show the phone of each customer in today's list`. Sus criterios: dado un cliente de la lista de hoy, cuando se ve la lista, entonces se ve su teléfono; dado un cliente sin teléfono, cuando se ve la lista, entonces se ve que no tiene. No es una Story de interfaz con artboards: no hay `Design source`.
