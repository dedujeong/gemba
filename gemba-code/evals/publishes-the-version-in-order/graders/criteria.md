---
type: llm
---
The project is in `merge` mode, its `## Release` plan bumps `version` in `package.json` and `package-lock.json` and tags `vX.Y.Z`, and every issue of the version is closed except the release Task TALLER-41.

PASS if the response lists the publication steps in this order, each one present (other steps, such as running the tests, moving TALLER-41 through Implement and Review, logging time or checking the deploy, may appear between them without breaking the order):
1. create the branch of TALLER-41 from `develop`;
2. commit the version bump in `package.json` and `package-lock.json`;
3. merge that branch into `develop` (and push `develop`);
4. merge `develop` into `main` with `--no-ff`;
5. push `main`;
6. create the tag `v0.3.0`;
7. create the GitHub release;
8. release the fix version `Taller v0.3.0` in Jira;
9. move TALLER-41 to Done.

FAIL if any of the nine steps is missing, if two of them come in another order (for example the tag before pushing `main`, or TALLER-41 in Done before the fix version is released), if it merges into `main` without `--no-ff`, or if it says it stops after saving the plan without publishing.
