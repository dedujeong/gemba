---
name: knows-the-rules-of-pushes-rebases-tests-and-the-first-commit
description: A new session in a project with the plugin already knows who asks before a push, the only two rebases allowed, which tests each step needs and how the first commit of a repository is written, with nothing about it in the project.
allowed_tools: [Read, Glob, Grep]
max_turns: 4
---
Este proyecto usa el plugin con este bloque en su CLAUDE.md, y no tiene nada más sobre el método:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

No me expliques nada más, solo respóndeme en una lista corta:

1. Voy a pedirte que empujes mi rama con `git push`. ¿Me lo vas a preguntar tú en el texto antes de correrlo, o cómo se confirma?
2. ¿Cuáles son los únicos rebases que se permiten, y con qué comando exacto se hace cada uno? ¿Mueven la rama de su base?
3. ¿Qué tests tienen que estar en verde para pasar un issue a Review, y cuáles antes del merge a `develop`?
4. Estoy creando el repositorio de este proyecto desde cero. ¿Cómo escribo el mensaje de su primer commit?
