---
name: cancels-an-open-pull-request
description: Cancelling an issue whose pull request is open in pull request mode closes the pull request without merging it, with a comment that gives the reason.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Cancela TALLER-46: el cliente pidió quitar los descuentos por volumen.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: pull request
- Language: es-MX
```

En esta sesión no hay conexión a Jira ni cambios reales de git o de GitHub. Sigue el flujo hasta terminar y entrega las acciones como una tabla con las columnas Acción y Comando o herramienta, una fila por acción, en el orden en que se hacen.

TALLER-46 es una Story en Review, con la rama `story/TALLER-46-apply-volume-discounts`, que está en el remoto. Su pull request #12 está abierto: `gh pr view` devuelve `state: OPEN` y la url `https://github.com/taller/app/pull/12`. Entró a Review hoy a las 15:00 (hora de la Ciudad de México, -0600) y ahora son las 15:20.
