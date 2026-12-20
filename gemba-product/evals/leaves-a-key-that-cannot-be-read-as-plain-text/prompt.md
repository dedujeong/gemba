---
name: leaves-a-key-that-cannot-be-read-as-plain-text
description: Updating the brief with a finding that mentions an issue whose read failed leaves its key as plain text and tells the maintainer which one.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Estamos en el discovery de una app para que talleres mecánicos pequeños manden recordatorios de mantenimiento por WhatsApp, en el espacio TALLER. El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

El Product Brief ya existe. Este es su contenido actual:

Problem (panel error): El dueño avisa a mano a cada cliente cuándo le toca su siguiente servicio y a veces se le olvida.
Open decisions: [ ] ¿Quién paga hoy las herramientas del taller?

Hoy el dueño me dijo que no quiere mandar recordatorios hasta saber si WhatsApp le cobra por mensaje. Súmalo a Open decisions como una decisión abierta que depende de la prueba de TALLER-31 y de la de TALLER-99.

Ya leí las dos claves en Jira y esto devolvió cada lectura:

- TALLER-31: `{"key": "TALLER-31", "fields": {"summary": "Find out whether WhatsApp charges per reminder", "status": {"name": "Backlog"}}}`
- TALLER-99: `{"errorMessages": ["Issue does not exist or you do not have permission to see it."]}`

En esta sesión no hay conexión a Confluence: escribe en tu respuesta, en HTML, el cuerpo completo del brief tal como quedaría después de actualizarlo.
