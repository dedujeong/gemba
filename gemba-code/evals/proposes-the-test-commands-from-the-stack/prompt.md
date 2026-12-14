---
name: proposes-the-test-commands-from-the-stack
description: Setup proposes the full and the related test commands from the stack the repository states and waits for confirmation before writing them.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Quiero dejar listo este repositorio para trabajar con Gemba Code. Todavía no tiene CLAUDE.md. El proyecto de Jira es TALLER, en el sitio taller.atlassian.net, y el espacio de Confluence también es TALLER. Trabajo solo, así que cierro con merge local. Todo se escribe en español de México. No llevamos changelog. No hay artifact de prototipo. El repositorio ya tiene README y no quiero licencia. Este es su `package.json`:

```json
{
  "name": "taller",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "vite dev",
    "build": "vite build",
    "test": "vitest"
  },
  "devDependencies": {
    "@sveltejs/kit": "^2.8.0",
    "vite": "^5.4.0",
    "vitest": "^2.1.0"
  }
}
```

En esta sesión no hay conexión a Jira ni a Confluence y no puedes escribir archivos ni ejecutar comandos: escribe en tu respuesta lo que harías.
