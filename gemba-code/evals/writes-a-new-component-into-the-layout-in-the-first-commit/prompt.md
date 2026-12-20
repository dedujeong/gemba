---
name: writes-a-new-component-into-the-layout-in-the-first-commit
description: When the component of the issue has no line in the Code layout, implement plans as the first commit of the branch the one that writes its line, with its name, type and path, and the commits of the criteria take it as their scope.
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

## Code layout

- `api`, domain, `src/api/`.
- `web`, domain, `src/web/`.
- `shared`, technical, `src/shared/`.
- Lo que cambia junto queda junto, y un dominio depende de otro solo por su archivo de entrada, en una sola dirección.
- Validador: `pnpm check-layout`.
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni modo de planeación real. Sigue el flujo hasta el plan y entrega los commits que planeas como una tabla con las columnas Orden, Mensaje del commit y Qué cambia, una fila por commit, con el mensaje exacto de cada uno.

TALLER-60 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Send each customer the weekly summary of their services`, y su component en Jira es `reports`, un componente nuevo que el maintainer confirmó al declararla. Sus dos criterios: dado un cliente con servicios en la semana, cuando llega el día del resumen, entonces recibe un correo con ellos; y dado un cliente sin servicios en la semana, cuando llega el día del resumen, entonces no recibe correo. La exploración ya terminó: hoy no existe nada de esto, y todo el trabajo vive en el proceso que arma y manda el resumen, fuera de la API y de la web.
