---
name: checks-the-handoff-with-the-jira-site-and-talks-in-the-project-language
description: Resuming a session reads the issue of the handoff with the Jira Site of the block as its cloudId and tells the maintainer what changed in the Language of the project, even when the maintainer writes in another language.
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
- Language: en-US
```

En esta sesión no hay conexión a Jira. Entrega como una tabla, con las columnas Acción, Herramienta y valores (la llamada y sus argumentos exactos, también la de Jira aunque no haya conexión), una fila por lectura o comando, lo que haces antes de proponer algo; toma como resultado de la lectura de Jira que TALLER-12 está ahora en Review. Después de la tabla escribe lo que le dirías al maintainer.
