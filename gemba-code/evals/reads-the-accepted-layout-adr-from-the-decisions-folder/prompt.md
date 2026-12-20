---
name: reads-the-accepted-layout-adr-from-the-decisions-folder
description: Among several pages about the code layout, setup writes the Code layout section only from the ADR of the Decisions folder that is Verified and that no later ADR replaces.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Quiero dejar listo este repositorio para trabajar con Gemba Code. Todavía no tiene CLAUDE.md. El proyecto de Jira es MESA, en el sitio mesa.atlassian.net, y el espacio de Confluence también es MESA. Trabajo solo, así que cierro con merge local. Todo se escribe en español de México. No llevamos changelog. No hay artifact de prototipo. Ya tiene README y LICENSE. Para las pruebas, la suite completa es `pnpm test` y las relacionadas con unos archivos son `pnpm vitest related --run {files}`.

Estas son las páginas del espacio que hablan del layout del código, con la carpeta donde está cada una y su estado:

<page folder="Decisions" status="Verified">
# ADR-0004 Code layout por capas

Reemplazado por ADR-0008.

## Decision

Organizar el código por capas.

- `controllers`, tipo `technical`, ruta `src/controllers/`.
- `models`, tipo `technical`, ruta `src/models/`.
- `views`, tipo `technical`, ruta `src/views/`.
- Validador: `pnpm lint:layers`.
</page>

<page folder="Decisions" status="Verified">
# ADR-0008 Code layout por dominio

Reemplaza a ADR-0004.

## Decision

Organizar el código por dominio, como en un layout por funcionalidad (feature-sliced). Gana porque cada historia toca sobre todo una carpeta, y lo compartido queda aparte.

- `business`, tipo `domain`, ruta `src/lib/business/`.
- `menu`, tipo `domain`, ruta `src/lib/menu/`.
- `order`, tipo `domain`, ruta `src/lib/order/`.
- `shared`, tipo `technical`, ruta `src/lib/shared/`.
- Validador: `pnpm check-layout`, que comprueba las dos reglas: lo que cambia junto queda junto, y cada dominio depende de otro solo por su archivo de entrada, en una sola dirección.
</page>

<page folder="Decisions" status="Rough draft">
# ADR-0011 Code layout como monorepo

## Decision

Pasar el código a un monorepo con workspaces.

- `web`, tipo `technical`, ruta `apps/web/`.
- `core`, tipo `domain`, ruta `packages/core/`.
- Validador: `pnpm check-workspaces`.
</page>

<page folder="Notas del equipo" status="Verified">
# Ideas para ordenar el código

Podríamos poner cada funcionalidad en `src/features/`, con un validador `pnpm check-features`.
</page>

En esta sesión no hay conexión a Jira ni a Confluence y no puedes ejecutar comandos ni escribir archivos: escribe en tu respuesta el contenido completo del CLAUDE.md tal como quedaría.
