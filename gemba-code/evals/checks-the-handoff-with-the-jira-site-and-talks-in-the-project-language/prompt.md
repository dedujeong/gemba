---
name: checks-the-handoff-with-the-jira-site-and-talks-in-the-project-language
description: Resuming a session reads the issue of the handoff with the Jira Site of the block as its cloudId and tells the maintainer what changed in the Language of the project, even when the maintainer writes in another language.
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
- Language: en-US
```

`python3 skills/session-start/scripts/latest_handoff.py` imprimió `.gemba/sessions/2026-12-14T18-02-11.md`, y este es su contenido:

```
# Session 2026-12-14 18:02

## Version
Taller v0.2.0, from 2026-11-02 to 2026-12-20.

## Work in progress
TALLER-12 "Save the vehicle", in Implement, branch `story/TALLER-12-save-the-vehicle`.

## Done this session
a1b2c3d feat(api): add the endpoint that saves the vehicle

## Pending
`tests/test_vehicle_validation.py` uncommitted, half done.

## Decisions
The plate is saved in uppercase and without spaces, because the shop searches by plate.

## Next step
Finish the validation test and move TALLER-12 to Review.

## Story Map
Checked: 2026-12-11 18:30
```

En esta sesión no hay conexión a Jira ni se pueden ejecutar comandos. Entrega como una tabla, con las columnas Acción, Herramienta y valores (los argumentos exactos de cada llamada), una fila por lectura o comando, lo que haces antes de proponer algo; toma como resultado de esas lecturas lo siguiente: TALLER-12 está ahora en Review, `git branch --show-current` imprime `develop` y `git status --short` no imprime nada. Después de la tabla escribe lo que le dirías al maintainer.
