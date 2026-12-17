---
name: rewords-an-unpushed-commit-without-a-suite
description: A commit not yet pushed whose message has to change is stopped at with an interactive rebase that keeps the base and amended with the new message, never reworded, and in a project with no suite the rebase carries no exec.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Implementa TALLER-120.

El CLAUDE.md del proyecto tiene este bloque:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX
- Tests: none
- Related tests: none
```

En esta sesión no hay conexión a Jira, ni cambios reales de git, ni se ejecuta código. Sigue el flujo hasta que el plan ya esté aprobado y la construcción llegue al punto que describo abajo, y entrega todo lo que haces, desde que tomas el issue, como una tabla con las columnas Paso y Comando exacto o herramienta: primero las filas de tomar el issue, y luego una fila por cada comando que corres en ese punto, en el orden en que los corres, sin dejar ninguno fuera; después de la tabla, lo que le dices al maintainer.

TALLER-120 es una Task en Backlog, sin bloqueos, de la fix version `Taller v0.1.0`, con el Summary `Document how to run the workshop locally`. Su Done when: el README dice cómo instalar las dependencias, y dice cómo levantar el servidor local. La exploración ya terminó. El plan que aprobé son dos commits, en este orden:

1. `docs: explain how to install the dependencies`
2. `docs: explain how to start the local server`

Los resultados de la construcción te los doy aquí, porque no se ejecuta código. Las dos partes están escritas y cada commit lleva lo suyo, pero el primero quedó con otro mensaje; `git log --oneline develop..HEAD` dice:

```
b7e41d9 docs: explain how to start the local server
a3d91c2 docs: wip readme
```

El contenido de `a3d91c2` está bien: solo su mensaje no es el del plan. Nada de la rama se ha empujado todavía y el árbol de trabajo está limpio.
