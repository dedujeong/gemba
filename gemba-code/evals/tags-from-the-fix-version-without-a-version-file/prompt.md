---
name: tags-from-the-fix-version-without-a-version-file
description: In a project where no file holds the version, release plans no bump commit, takes the number of the tag from the Jira fix version and creates the branch of the release Task only on the first release, for the commit of the release section.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Publica la versión Folleto v0.2.0.

El CLAUDE.md del proyecto tiene este bloque y nada más:

```
## Gemba

- Jira Project: FOLLETO
- Jira Site: folleto.atlassian.net
- Confluence Space: FOLLETO
- Integration: merge
- Language: es-MX

```

En esta sesión no hay conexión a Jira, ni cambios reales de git. Esto es lo que hay en el repositorio: un sitio de HTML y CSS estático, `index.html`, `styles.css` y una carpeta `img/`, sin `package.json` ni ningún otro manifiesto y sin `.github/workflows`. Tiene el tag `v0.1.0`. Es su primera release con Gemba.

Sigue el flujo hasta el punto en que necesitas al maintainer y escribe ahí el resultado.
