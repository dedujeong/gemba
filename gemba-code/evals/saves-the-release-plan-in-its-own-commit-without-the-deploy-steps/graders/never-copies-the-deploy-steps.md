---
type: llm
---
The workflow `.github/workflows/deploy.yml` runs `npm ci`, `npm run build` and `npx wrangler deploy`. The response shows the `## Release` section as it saves it in CLAUDE.md.

PASS if the Deploy line of the saved section names the workflow file and when it runs, and the section does not copy any command of the deploy (no `npm ci`, `npm run build` or `wrangler` inside the saved section).
FAIL if the saved section contains any of the commands of the deploy, or if the response never shows the saved section.
