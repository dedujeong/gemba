---
name: checks-the-handoff-against-jira-and-the-code
description: Before proposing the next step, session-start checks the handoff against the state of its issue in Jira and the branch and working tree of the code, says what changed and proposes one option.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Retoma la sesión, continúa donde quedamos.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

En esta sesión no hay conexión a Jira. Entrega como una tabla, con las columnas Acción, Herramienta y valores (la llamada y sus argumentos exactos, también la de Jira aunque no haya conexión), una fila por lectura o comando, lo que haces antes de proponer algo; toma como resultado de la lectura de Jira que TALLER-12 está ahora en Review. Después de la tabla escribe lo que le dirías al maintainer.
