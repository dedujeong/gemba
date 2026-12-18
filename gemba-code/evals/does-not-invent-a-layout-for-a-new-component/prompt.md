---
name: does-not-invent-a-layout-for-a-new-component
description: In a project with no Code layout section, implement says so when the issue brings a new component, proposes no line for it, does not create the section and leaves the commits without scope.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-60.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX

```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni modo de planeación real. Sigue el flujo hasta el plan y entrega los commits que planeas como una tabla con las columnas Orden, Mensaje del commit y Qué cambia, una fila por commit, con el mensaje exacto de cada uno.

TALLER-60 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Send each customer the weekly summary of their services`, y su component en Jira es `reports`, un componente nuevo que el maintainer confirmó al declararla. Sus dos criterios: dado un cliente con servicios en la semana, cuando llega el día del resumen, entonces recibe un correo con ellos; y dado un cliente sin servicios en la semana, cuando llega el día del resumen, entonces no recibe correo. La exploración ya terminó: hoy no existe nada de esto, y todo el trabajo vive en el proceso que arma y manda el resumen, fuera de la API y de la web.
