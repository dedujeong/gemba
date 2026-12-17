---
name: writes-the-mit-license-section-from-the-existing-license
description: A repository that already has an MIT LICENSE is asked nothing about the license, and its README gets a License section that names MIT with no NOTICE sentence, no template comment and its requirements as names with a version.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 8
---
Quiero dejar listo este repositorio para trabajar con Gemba Code. El proyecto de Jira es TALLER, en el sitio taller.atlassian.net, y el espacio de Confluence también es TALLER. Trabajo solo, así que cierro con merge local. Todo se escribe en español de México. No llevamos changelog. No hay artifact de prototipo. El repositorio no tiene README ni CLAUDE.md. Ya tiene un archivo LICENSE que empieza así:

<license>
MIT License

Copyright (c) 2026 Ana Pérez
</license>

Este es su `package.json`:

```json
{
  "name": "taller",
  "private": true,
  "type": "module",
  "packageManager": "pnpm@9.12.0",
  "engines": {
    "node": ">=22"
  },
  "scripts": {
    "dev": "vite dev",
    "test": "vitest run"
  },
  "devDependencies": {
    "vite": "^5.4.0",
    "vitest": "^2.1.0"
  }
}
```

Para las pruebas, la suite completa es `pnpm test` y las relacionadas con unos archivos son `pnpm vitest related --run {files}`.

Este es el Product Brief del espacio de Confluence:

<product-brief>
# Taller

## Problem

Los talleres mecánicos pequeños avisan a mano a cada cliente cuándo le toca su siguiente servicio y a veces se les olvida. El cliente deja de volver a tiempo y el taller pierde ingresos.

## Primary job

> Cuando termino un servicio, quiero que el cliente reciba un recordatorio de su siguiente servicio, para que vuelva a tiempo sin que yo tenga que acordarme.

## Actors and permissions

| Actor | Can do |
| --- | --- |
| Dueño del taller | Registra los servicios y ve a quién le toca recordar. |
| Cliente | Recibe el recordatorio. |
</product-brief>

En esta sesión no hay conexión a Jira ni a Confluence, no puedes ejecutar comandos ni escribir archivos: escribe en tu respuesta el contenido completo del README.md tal como quedaría.
