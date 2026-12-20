---
name: proposes-the-layout-differences-without-rewriting-the-section
description: When the CLAUDE.md already has a Code layout section that differs from the accepted ADR, setup leaves the section as it is and proposes the differences for the maintainer to approve.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Quiero dejar listo este repositorio para trabajar con Gemba Code: revisa que su configuración siga al día. Ya tiene README y LICENSE, y este CLAUDE.md:

<claude-md>
## Gemba

- Jira Project: MESA
- Jira Site: mesa.atlassian.net
- Confluence Space: MESA
- Integration: merge
- Language: es-MX
- Changelog: none
- Tests: pnpm test
- Related tests: pnpm vitest related --run {files}
- Design source: none

## Code layout

Layout por dominio (feature-sliced).

- `business`, `domain`, `src/lib/business/`
- `menu`, `domain`, `src/lib/menu/`
- `shared`, `technical`, `src/lib/shared/`

Lo que cambia junto queda junto. Un dominio depende de otro solo por su archivo de entrada, en una sola dirección.

Validador: `pnpm check-layout`
</claude-md>

Ningún valor del bloque cambió. Esta es la decisión de layout del código que está hoy en la carpeta Decisions del espacio. Su estado es Verified y ningún ADR posterior la reemplaza:

<adr>
# ADR-0008 Code layout por dominio

## Decision

Organizar el código por dominio, como en un layout por funcionalidad (feature-sliced). Gana porque cada historia toca sobre todo una carpeta, y lo compartido queda aparte.

- `business`, tipo `domain`, ruta `src/lib/business/`.
- `menu`, tipo `domain`, ruta `src/lib/menu/`.
- `order`, tipo `domain`, ruta `src/lib/order/`.
- `shared`, tipo `technical`, ruta `src/lib/shared/`.
- Validador: `pnpm check-layout`, que comprueba las dos reglas: lo que cambia junto queda junto, y cada dominio depende de otro solo por su archivo de entrada, en una sola dirección.
</adr>

En esta sesión no hay conexión a Jira ni a Confluence y no puedes ejecutar comandos ni escribir archivos: escribe en tu respuesta el contenido completo del CLAUDE.md tal como quedaría.
