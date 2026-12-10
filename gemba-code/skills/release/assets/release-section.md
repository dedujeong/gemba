# Release section

The `## Release` section of the project's `CLAUDE.md`, right after `## Code layout` or, without it, after `## Gemba`. It says where each step lives, never how the step is done: it names files and fields in code and never copies a command of the deploy, which stays in its workflow. Four lines, in this order; `Check` is left out when there is no deploy.

- Version: the field and the file or files that hold the version, or `none; the fix version in Jira is the version` when no file holds it.
- Tag: the form of the tag.
- Deploy: the workflow that deploys and when it runs, or `none`.
- Check: how the deploy is known to have worked.

## A marketplace with two plugins, without a deploy

```markdown
## Release

- Version: `version` in `gemba-code/.claude-plugin/plugin.json` and `gemba-product/.claude-plugin/plugin.json`, one per plugin.
- Tag: `claude plugin tag <plugin> --push`.
- Deploy: none.
```

## An app with a deploy

```markdown
## Release

- Version: `version` in `package.json` and `package-lock.json`.
- Tag: `vX.Y.Z`.
- Deploy: `.github/workflows/deploy.yml`, on push to `main`.
- Check: the run of `deploy.yml` on `main` ends green.
```

## A project without a version file

```markdown
## Release

- Version: none; the fix version in Jira is the version.
- Tag: `vX.Y.Z`.
- Deploy: none.
```
