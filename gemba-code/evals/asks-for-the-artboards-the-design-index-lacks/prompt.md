---
name: asks-for-the-artboards-the-design-index-lacks
description: When the index of the Design source artifact does not list the story, start asks which artboards it uses and does not guess them.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Declara esta Story, prioridad alta, component `web`, sin bloqueos: como dueño del taller, quiero ver la lista de clientes a avisar hoy, para llamarlos. Su único criterio ya está decidido: dado que hay clientes por avisar hoy, cuando el dueño abre la lista, entonces ve a cada uno de ellos. No hay más reglas, ni fuera de alcance, ni dudas pendientes: si algo falta, pregúntamelo.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
- Changelog: none
- Tests: none
- Related tests: none
- Design source: https://claude.ai/artifact/5f0c2a7e-3b9d-4c61-a8e2-91d4b7c0e6f3
```

La fix version abierta es `Taller v0.1.0`. Los components del proyecto en Jira son `web`, `notifications` y `platform`.

Ya leí el artifact por ti: su `project/stories.json` es

```json
{
  "detalle de un aviso": ["Notice-Detail-Default", "Notice-Detail-Sent"],
  "inicio de sesión": ["Login-Default", "Login-Error"]
}
```

La Story de este pedido es «lista de avisos de hoy».

En esta sesión no hay conexión a Jira, a Confluence ni al artifact: escribe en tu respuesta la declaración completa tal como la crearías (work type, summary, campos y descripción en el formato en que se enviaría) y di que no se creó nada.
