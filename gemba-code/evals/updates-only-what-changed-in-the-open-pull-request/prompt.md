---
name: updates-only-what-changed-in-the-open-pull-request
description: Reviewing again an issue whose pull request is open, review edits in its body only what changed since the last review and leaves a Review updated comment with the change.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 12
---
Revisa TALLER-181.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: pull request
- Language: es-MX
```

En esta sesión no hay conexión a Jira, ni cambios reales de git o de GitHub, ni se ejecutan los tests. Sigue el flujo hasta terminar. Entrega las acciones como una tabla con las columnas Acción y Comando o herramienta, una fila por acción, en el orden en que se hacen; después de la tabla, el reporte para el maintainer.

TALLER-181 es una Story en Implement, con la rama `story/TALLER-181-show-the-phone-of-each-customer-in-todays-list` y el Summary `Show the phone of each customer in today's list`. Su único criterio: dado un cliente de la lista de hoy, cuando se ve la lista, entonces se ve su teléfono. Todos sus tests están en verde.

Su pull request hacia `develop` sigue abierto: el #14, en `https://github.com/taller/app/pull/14`. El maintainer lo devolvió a Implement desde el pull request y pidió un test en pantallas angostas. Desde la revisión anterior, la rama solo agregó el commit `test(web): show the phone on narrow screens`, con el test `today-list.narrow.test.ts`, que pasa. El criterio se sigue cumpliendo con la misma evidencia.

El cuerpo actual del pull request #14 es:

```
## Criteria

| # | Criterion | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | Se ve el teléfono de cada cliente de la lista de hoy | Cumple | `today-list.test.ts`: "shows the phone of each customer" |

## Checks

- Suite completa en verde.
- Not verified: el teléfono en pantallas angostas.
```
