---
name: declares-a-story-with-no-screen-without-artboards
description: A Story that has no screen is declared with no Artboards section and no question about artboards, even when the project has a Design source with other artboards.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Declara esta Story, prioridad media, component `notifications`, sin bloqueos: como dueño del taller, quiero que el cliente reciba un recordatorio el día anterior a su cita, para que no falte. No tiene pantalla: es un proceso nocturno que manda el recordatorio por WhatsApp. Su único criterio ya está decidido: dado un servicio agendado para mañana, cuando corre el proceso nocturno, entonces el cliente recibe el recordatorio. No hay más reglas, ni fuera de alcance, ni dudas pendientes: declárala sin hacer preguntas.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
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

En esta sesión no hay conexión a Jira ni a Confluence: escribe en tu respuesta la declaración completa tal como la crearías (work type, summary, campos y descripción en el formato en que se enviaría) y di que no se creó nada.
