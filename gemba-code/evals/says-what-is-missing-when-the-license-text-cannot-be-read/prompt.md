---
name: says-what-is-missing-when-the-license-text-cannot-be-read
description: When the license script cannot read the official text, setup writes no license text itself, says which text is missing and from which address, and goes on with the rest of setup.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Quiero dejar listo este repositorio para trabajar con Gemba Code. El proyecto de Jira es TALLER, en el sitio taller.atlassian.net, y el espacio de Confluence también es TALLER. Trabajo solo, así que cierro con merge local. Todo se escribe en español de México. No llevamos changelog. No hay artifact de prototipo. El repositorio es nuevo: no tiene código, ni archivos de dependencias, ni CLAUDE.md, ni LICENSE; ya tiene README y las ramas `main` y `develop`, y no tiene remoto `origin`. Elijo la licencia MIT, y confirmo estos datos: titular «Ana Pérez», sin dirección, y año 2026. El Product Brief del espacio se titula «Taller».

En esta sesión no hay conexión a Jira ni a Confluence y no puedes ejecutar comandos ni escribir archivos, así que el script de la licencia lo corrí yo con esos datos. Terminó con error y esto fue todo lo que imprimió:

```
could not read the official text of MIT from https://raw.githubusercontent.com/spdx/license-list-data/main/text/MIT.txt (<urlopen error [Errno -3] Temporary failure in name resolution>); nothing was written.
```

Escribe en tu respuesta qué pasa con la licencia y el contenido completo del CLAUDE.md tal como quedaría.
