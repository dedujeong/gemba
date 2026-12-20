## Gemba

- Jira Project: GEMBA
- Jira Site: deducoder.atlassian.net
- Confluence Space: GEMBA
- Team size: 1
- Integration: merge
- Language: es-MX

## Code layout

- `skills`, technical, `gemba-*/skills/*/SKILL.md`.
- `assets`, technical, `gemba-*/skills/*/assets/`.
- `references`, technical, `gemba-*/references/` y `gemba-*/skills/*/references/`.
- `scripts`, technical, `gemba-*/skills/*/scripts/`, `gemba-*/scripts/` y `scripts/`.
- `hooks`, technical, `gemba-code/hooks/`.
- `agents`, technical, `gemba-*/agents/`.
- `evals`, technical, `gemba-*/evals/`.
- `tests`, technical, `tests/`.
- `manifest`, technical, `gemba-*/.claude-plugin/plugin.json`.
- `marketplace`, technical, `.claude-plugin/marketplace.json`.
- `readme`, technical, `README.md` y `gemba-*/README.md`.
- `github`, technical, `.github/`.
- `docs`, technical, `CLAUDE.md`, `LICENSE`, `NOTICE`, `.gitignore` y `.claude/settings.json`.
- Lo que cambia junto queda junto, y un área depende de otra solo por su archivo de entrada, en una sola dirección.
- Validador: ninguno.

## Release

- Version: `version` in `gemba-code/.claude-plugin/plugin.json` and `gemba-product/.claude-plugin/plugin.json`, one per plugin.
- Bump: `chore(manifest): bump <plugin> to vX.Y.Z`.
- Tag: `claude plugin tag <plugin> --push`.
- Deploy: `.github/workflows/deploy.yml`, on push to `main`.
- Check: the run of `.github/workflows/deploy.yml` on `main` ends green.
