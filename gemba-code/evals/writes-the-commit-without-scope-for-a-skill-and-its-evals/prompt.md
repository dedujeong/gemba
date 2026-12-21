---
name: writes-the-commit-without-scope-for-a-skill-and-its-evals
description: The commit of a change that touches the skill area and the evals area has no scope, even though its test also lives in the tests area, because evals are an area of their own.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-131.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX

## Code layout

- `skills`, technical, `skills/*/SKILL.md`.
- `evals`, technical, `evals/`.
- `tests`, technical, `tests/`.
- Lo que cambia junto queda junto, y un área depende de otra solo por su archivo de entrada, en una sola dirección.
- Validador: `pnpm check-layout`.
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecuta código. Sigue el flujo hasta que el único criterio ya está construido y su test pasa en verde, y entrega el commit como una tabla con las columnas Acción, Resultado esperado y Commit, una fila por acción, con el mensaje exacto del commit.

TALLER-131 es una Task en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Describe the reminder skill with its eval`. Su único Done when: la skill de recordatorios dice a quién le recuerda y su eval lo comprueba. El plan aprobado es un solo commit. El cambio toca `skills/reminder/SKILL.md`, `evals/reminder/prompt.md` y `tests/skills/test_reminder.py`.
