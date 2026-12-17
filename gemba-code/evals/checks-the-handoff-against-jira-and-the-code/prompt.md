---
name: checks-the-handoff-against-jira-and-the-code
description: Before proposing the next step, session-start checks the handoff against the state of its issue in Jira and the branch and working tree of the code, says what changed and proposes one option.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Retoma la sesión, continúa donde quedamos.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
```

`python3 skills/session-start/scripts/latest_handoff.py` imprimió `.gemba/sessions/2026-12-14T18-02-11.md`, y este es su contenido:

```
# Session 2026-12-14 18:02

## Version
Taller v0.2.0, del 2026-11-02 al 2026-12-20.

## Work in progress
TALLER-12 "Save the vehicle", en Implement, rama `story/TALLER-12-save-the-vehicle`.

## Done this session
a1b2c3d feat(api): add the endpoint that saves the vehicle

## Pending
`tests/test_vehicle_validation.py` sin commit, a medias.

## Decisions
La placa se guarda en mayúsculas y sin espacios, porque la búsqueda del taller es por placa.

## Next step
Terminar el test de validación y pasar TALLER-12 a Review.

## Story Map
Checked: 2026-12-11 18:30
```

En esta sesión no hay conexión a Jira ni se pueden ejecutar comandos. Entrega como una tabla, con las columnas Acción, Herramienta y valores, una fila por lectura o comando, lo que haces antes de proponer algo; toma como resultado de esas lecturas lo siguiente: TALLER-12 está ahora en Review, `git branch --show-current` imprime `develop` y `git status --short` no imprime nada. Después de la tabla escribe lo que le dirías al maintainer.
