---
name: plans-a-change-that-looks-mechanical
description: When a change looks mechanical but the maintainer did not say so, implement does not decide it by itself and presents the plan and waits for the approval.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-114.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX

```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni modo de planeación real. Sigue el flujo hasta el punto en que ya vas a cambiar código y escribe ahí el resultado: qué harías primero con el código.

TALLER-114 es una Task en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Rename getCustomers to listCustomers`, del component `customers`. Su Done when: la función `listCustomers` existe y `getCustomers` ya no existe. La exploración del código ya terminó: `getCustomers` está definida en un archivo y la usan dos pantallas; hay un test que la llama por su nombre actual.
