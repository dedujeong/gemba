---
name: reads-no-design-for-a-story-with-no-screen
description: Walking a Story that has no screen, implement reads no design, neither the artifact nor the Design page, and does not ask for artboards.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-113.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
- Tests: npx vitest run
- Related tests: npx vitest related --run {files}
- Design source: https://claude.ai/artifact/5f0c2a7e-3b9d-4c61-a8e2-91d4b7c0e6f3
```

En esta sesión no hay conexión a Jira, ni a Confluence, ni al artifact, ni cambios reales de git. Sigue el flujo hasta terminar la exploración, antes de cambiar cualquier archivo del proyecto, y entrega lo que lees o corres en ella como una tabla con las columnas Acción, Herramienta y valores, una fila por lectura o comando; toma como resultado de las lecturas lo siguiente.

TALLER-113 es una Story en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, component `notifications`, con el Summary `Send the reminder the day before`. No tiene pantalla: es un proceso nocturno que manda el recordatorio por WhatsApp. Su descripción es:

```
Como dueño del taller, quiero que el cliente reciba un recordatorio el día anterior, para que no falte a su cita.

### Acceptance criteria
- Dado un servicio agendado para mañana, cuando corre el proceso nocturno, entonces el cliente recibe el recordatorio.
```

El artifact del prototipo abre sin problema y tiene seis artboards de las pantallas del admin; la página `Design` del espacio también los lista en su sección `Prototype`. El proceso nocturno está en `src/notifications/nightly.ts` y su prueba en `src/notifications/nightly.test.ts`.
