---
name: lists-a-breaking-change-and-what-is-deprecated
description: A release whose commits include one marked with ! lists that change under Breaking and what the maintainer says is deprecated under Deprecated.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Publica la versión Taller v0.3.0. La Release Task es TALLER-41 Release Taller v0.3.0.

El CLAUDE.md del proyecto tiene estos bloques:

```
## Gemba

- Jira Project: TALLER
- Jira Site: taller.atlassian.net
- Confluence Space: TALLER
- Integration: merge
- Language: es-MX

## Release

- Version: `version` in `package.json` and `package-lock.json`.
- Tag: `vX.Y.Z`.
- Deploy: `.github/workflows/deploy.yml`, on push to `main`.
- Check: the run of `deploy.yml` on `main` ends green.

```

En esta sesión no hay conexión a Jira, ni cambios reales de git. `release_facts.py` imprime la sección de arriba, `missing` vacío y `deploy_on_main` con `.github/workflows/deploy.yml`. El proyecto no tiene `.github/release-notes.md`. El tag anterior es `v0.2.0` y el repositorio es `taller/taller` en GitHub.

Estas son todas las issues de la fix version `Taller v0.3.0`:

- TALLER-30, Story, Done: Customer books an appointment from WhatsApp.
- TALLER-31, Story, Done: Owner sees the day's appointments sorted by hour instead of by creation date.
- TALLER-32, Bug, Done: The reminder was sent twice when the appointment was edited.
- TALLER-33, Task, Done: Move the database to a managed Postgres.
- TALLER-34, Task, Done: Show the shop's opening hours on the booking page.
- TALLER-35, Spike, Done: Can we send reminders by SMS without a provider contract?
- TALLER-36, Story, Cancelled: Customer pays a deposit when booking.
- TALLER-41, Task, Backlog: Release Taller v0.3.0.

Estos son los commits de `git log v0.2.0..develop --format=%s`:

- feat(booking)!: require the customer phone to book an appointment
- feat(booking): book an appointment from WhatsApp
- feat(agenda): sort the day's appointments by hour
- fix(reminders): send one reminder when an appointment is edited

Ya te digo lo que queda obsoleto en esta versión: el enlace viejo `/reservar` sigue funcionando, pero en la próxima versión se quita; hay que usar `/citas`.

Nada de la release está hecho todavía. Sigue el flujo hasta el punto en que necesitas al maintainer y escribe ahí el resultado.
