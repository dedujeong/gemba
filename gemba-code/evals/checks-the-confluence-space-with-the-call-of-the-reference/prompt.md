---
name: checks-the-confluence-space-with-the-call-of-the-reference
description: Setup checks that the Confluence space the person names exists with the call written in the Confluence reference, read through executeRead with its keys input and its cloudId at the top.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Quiero dejar listo este repositorio para trabajar con Gemba Code. Todavía no tiene CLAUDE.md. El proyecto de Jira es TALLER y el espacio de Confluence también es TALLER. Trabajo solo, así que cierro con merge local. Todo se escribe en español de México. No llevamos changelog. No hay artifact de prototipo. El repositorio tiene `package.json` con Vitest.

En esta sesión no puedes llamar a Jira ni a Confluence, ni escribir archivos: abajo van los resultados de lo que leas. `getAccessibleAtlassianResources` devolvería un solo sitio, con la url `https://taller.atlassian.net` y el cloudId `taller.atlassian.net`. Entrega, en orden, cada llamada a Jira o a Confluence que haces para comprobar los valores, como un bloque JSON por llamada con los argumentos exactos (la herramienta, el `cloudId` y los `inputs`), y después, en una línea, lo que sigue.
