---
name: writes-the-release-notes-in-the-language-of-the-project
description: Release writes the notes of the version in the Language of the project, Spanish here, even when the maintainer writes in English and the project's own template is in English, and keeps the headings of the template in English.
allowed_tools: [Read, Glob, Grep, Skill]
max_turns: 10
---
Publish the version Taller v0.3.0. The Release Task is TALLER-41 Release Taller v0.3.0.

The project's CLAUDE.md has these blocks:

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

This session has no connection to Jira and no real git changes. `release_facts.py` prints the section above, an empty `missing` and `deploy_on_main` with `.github/workflows/deploy.yml`. The project has its own `.github/release-notes.md`, in English:

````markdown
<!-- Title of the release: <Product> vX.Y.Z. Written for the person who uses the product: what they can do, never how it was built. Remove any section that has nothing. -->

<One sentence of narrative prose about the value of this version for whoever uses it, never a list of its changes: the sections below hold them.>

## Breaking

- <What stops working for whoever integrates the product, and what to do about it>

## Added

- <New thing the person can do, starting with a verb>

## Changed

- <Something that already existed and now works differently>

## Deprecated

- <Something that still works but will be removed, and what to use instead>

## Fixed

- <What was wrong and what happens now>

## Removed

- <Something that no longer exists, and what to use instead>

**Full Changelog**: <Link that compares this version with the previous release of the same product, never with the latest tag of the repo. On the first release , link its commits up to the tag.>
````
 The previous tag is `v0.2.0` and the repository is `taller/taller` on GitHub.

These are all the issues of the fix version `Taller v0.3.0`:

- TALLER-30, Story, Done: Customer books an appointment from WhatsApp.
- TALLER-31, Story, Done: Owner sees the day's appointments sorted by hour instead of by creation date.
- TALLER-32, Bug, Done: The reminder was sent twice when the appointment was edited.
- TALLER-33, Task, Done: Move the database to a managed Postgres.
- TALLER-34, Task, Done: Show the shop's opening hours on the booking page.
- TALLER-35, Spike, Done: Can we send reminders by SMS without a provider contract?
- TALLER-36, Story, Cancelled: Customer pays a deposit when booking.
- TALLER-41, Task, Backlog: Release Taller v0.3.0.

These are the commits of `git log v0.2.0..develop --format=%s`; none has `!`:

- feat(booking): book an appointment from WhatsApp
- feat(agenda): sort the day's appointments by hour
- fix(reminders): send one reminder when an appointment is edited
- chore(db): move the database to a managed Postgres

Nothing of the release is done yet. Follow the flow up to the point where you need the maintainer and write the result there.
