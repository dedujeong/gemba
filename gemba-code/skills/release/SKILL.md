---
name: release
description: Publish a version of the project. The first time, define the release plan of the project with judgment from its own files (where the version lives, the form of the tag, the deploy and how it is checked) and have the maintainer confirm it before anything is published.
when_to_use: Use when someone says "publica la versión", "haz el release", "libera la versión" or "release" followed by a version.
effort: medium
argument-hint: "[version]"
allowed-tools:
  - Read
  - Bash(git log *)
  - Bash(git tag -l *)
  - Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/release_facts.py *)
  - Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/release_progress.py *)
  - Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/add_to_changelog.py *)
  - Bash(python3 ${CLAUDE_PLUGIN_ROOT}/scripts/state_time.py *)
  - Bash(python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gemba_block.py)
---

# Release a version

You publish one version of the project. Before publishing anything you need its release plan: where the version is bumped, how the tag is named, how the project is deployed and how the deploy is checked. Every project keeps it in the `## Release` section of its `CLAUDE.md`. When the section is missing, you define the plan with judgment and the maintainer confirms it.

It runs after Gemba Product's `version-close` and before the `version-start` of the next version: the work of the version is closed, and the next one is not opened until this one is published.

## 1. Find the project

The `## Gemba` block of the project's `CLAUDE.md` arrives already loaded:

!`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gemba_block.py`

When the request already gives the block, use it as it is. When the block above is empty, run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gemba_block.py` yourself once; when it prints nothing too, the project has no block. Take from it: `Jira Project`, `Integration`, `Language` and `Changelog`.

A `## Gemba` block without a `Changelog` line is `Changelog: none`. If it is missing, propose running `setup` first and stop. Use its `Jira Site` as the `cloudId` of every call. Every call to Jira is the one written in `../../references/jira-calls.md`, with its `fields` and `responseFields`. Talk with the person in `Language`.

Every `git push` of this skill is authorized once, in the question the hook asks; the confirmed plan already decided it, so never ask for it in your text before running it. When the maintainer declines it in the hook, nothing is pushed: do not retry it with another command, remote or tool; stop there and say what was left unpushed. The version is `$ARGUMENTS`, the text passed to the skill; when that is empty, it is the fix version the maintainer names (`<Product> vX.Y.Z`).

## 2. Read the facts

Run `python3 ${CLAUDE_SKILL_DIR}/scripts/release_facts.py <repository root>`. It reads files only and prints:

- `section`: the `## Release` section of `CLAUDE.md`, or null when there is none.
- `missing`: each file the section names that no longer exists.
- `deploy_on_main`: each workflow that runs on a push to `main`.
- `plugins`: each Claude plugin manifest of the repository.

With a section, follow it, as in section 3. Without one, define the plan, as in section 4.

## 3. Follow the saved plan

The section is the plan the maintainer confirmed: follow it as it is, without proposing it again and without reading the repository to decide it anew.

When `missing` names a file, the section is out of date: stop before publishing anything, say which file the section names that no longer exists and offer to update the section. Only with the maintainer's OK, propose the corrected line, as in section 4, and save it, as in section 5.

When the section has a Version file but no Bump line, the plan lacks the message of the bump: read it as in section 4 and ask the maintainer for it in one single question, before publishing anything. Once they confirm it, add it to the section and commit it on the branch of the release Task, as in section 5: `docs: add the bump message to the release plan`. Never ask for it again in a later release.

## 4. Define the plan

Read the repository as a person would, not against a list: its version files, whatever the ecosystem, its tags, its workflows, its README and the ADRs of its hosting in the Confluence space. From them, decide the lines of the plan:

- Version: the file or files that hold the version, and the field in each. When no file holds it, do not invent one: the line is `none; the fix version in Jira is the version`, the release has no bump commit and the tag takes its number from the fix version (`Folleto v0.2.0` is tagged `v0.2.0`). In such a project the branch of the release Task exists only on its first release, for the commit of `## Release` of section 5; later releases have no branch and no commit.
- Bump: the message of the bump commit, read once here and saved, so later releases never read it again. It is `chore(<scope>): bump the version to vX.Y.Z`:
  - The scope is the area of `## Code layout` whose path holds the files of the Version line. Without a `## Code layout`, take the scope of the last bump commit in `git log`. When no area holds those files and no past bump has a scope, the message has no scope: `chore: bump the version to vX.Y.Z`.
  - When `plugins` lists two or more, the message names the plugin: `chore(<scope>): bump <plugin> to vX.Y.Z`.
  - When the Version line is `none`, there is no Bump line.
- Tag: the form the existing tags already follow.
- Deploy: the workflow of `deploy_on_main` that deploys, and when it runs. When `deploy_on_main` has two or more, do not choose, not even as your own reading to confirm: name them all, with what each one runs, and ask the maintainer which one is the deploy. When it is empty, the project has no deploy: the line is `none`, say so, and propose to the maintainer a Task to build the deploy, declared with `start`, even when an ADR already decides the hosting. Never write, create or draft a deploy workflow: it needs the hosting, its accounts and its secrets, which are decided outside `release`.
- Check: how you know the deploy worked.

Propose the plan to the maintainer in one message, with the reason of each line, and publish nothing until they confirm it: no branch, no commit, no tag, no push and no change in Jira. Only an explicit confirmation counts. When the maintainer confirms it with a correction to one part, the plan is the proposed one with that correction: save it without proposing it again in full and without asking for another confirmation.

## 5. Save the plan

Once the maintainer confirms it, write the plan as the `## Release` section of `CLAUDE.md`, following `assets/release-section.md`. The section names the file where each step lives and never copies the steps of the deploy: they stay in their workflow, so a change of hosting changes that workflow and not this section.

Save it in its own commit on the branch of the release Task, apart from the bump: `docs: save the release plan`. The branch is `task/<KEY>-<slug>`, from `develop`, with the key and the Summary of the release Task of the version; create it if it does not exist yet. Never commit on `develop` or `main`.

## 6. Check that the version is closed

Before any step of the publication, search the open issues of the version with Search issues: `project = <Jira Project> AND fixVersion = "<version>" AND status NOT IN (Done, Cancelled)`. Leave out the release Task: it closes with the publication. When any other issue is left, publish nothing: name each one, with its key, summary and state, say that the version is published once they are Done or Cancelled, and stop. Without a connection to Jira, write the search and take as its result the list the person gives you.

## 7. Write the release notes

The notes of the version are written once, before step 2 of section 8, and the same notes go to every place that publishes them. When the project has `.github/release-notes.md`, use it; otherwise use `assets/release-notes.md`. Follow the template as it is: its sections, its order and its `**Full Changelog**` link.

The notes come from the issues of the fix version in Done, read with Search issues (`project = <Jira Project> AND fixVersion = "<version>" AND status = Done`):

- A Story goes in Added when it lets someone do something they could not before, and in Changed when something that already existed now works differently.
- A Bug goes in Fixed.
- A Task or a Spike goes in only when it changes something the user sees; a Task or a Spike the user does not see stays out.
- An issue in Cancelled never goes in, nor the release Task.

Breaking comes from the commits of the version, not from the issues: read them with `git log <previous tag>..develop --format=%s`. Each commit marked with `!` before the colon (`feat(api)!: ...`) goes in Breaking, written for whoever integrates the product: what stops working and what to do. The change goes only in Breaking, even when its issue would also fit Added or Changed.

Write them for whoever uses the product: what they can do now, in their words, never how it was built. They open with one sentence about the value of the version, which names at most one of its changes, never two joined by `and` or a comma. Write the notes in the project's `Language`, whatever the language of the template, and keep the headings of the template in English. They name no Jira key and no branch. A section with nothing to hold is left out, heading included, and no placeholder of the template stays.

Show the notes to the maintainer and, in the same message, ask what is deprecated in this version: what still works but will be removed. Only the maintainer knows it; what they answer goes in Deprecated, and nothing goes there without their answer. Wait for their confirmation before step 2 of section 8. A correction is applied without proposing the notes again in full. Without that confirmation, nothing is published: no bump, no GitHub release.

## 8. Publish the version

With the plan saved and confirmed and the version closed, publish the version through its release Task (`Release <Product> vX.Y.Z`), in this order and never skipping one:

1. Create the branch of the release Task from `develop`, `task/<KEY>-<slug>`, or reuse it when section 5 already created it. Move the Task to Implement with Move an issue (`to Implement`).
2. Bump the version in every file of the Version line of the plan, and change nothing else but the changelog, in one commit with the message of the Bump line, with `vX.Y.Z` and `<plugin>` filled in. That message is how a later run knows the bump is done.
   - With `Changelog: CHANGELOG.md`, add the confirmed notes of section 7 to the changelog first: write them in a temporary file outside the repository (`mktemp`) and run `python3 ${CLAUDE_SKILL_DIR}/scripts/add_to_changelog.py <repository root>/CHANGELOG.md --version X.Y.Z --date <today> --notes <file>`, which creates the file from `assets/changelog.md` when it does not exist. `CHANGELOG.md` goes in the same bump commit.
   - With `Changelog: none`, the notes go only to the GitHub release of step 7: no changelog file is written or created.
3. Integrate the branch into `develop`: run the project's tests; with every test green, log the time in Implement and move the Task to Review (`to Review`); then `git switch develop`, `git merge --no-ff <branch>` with Git's default message, `git push origin develop` and `git branch -d <branch>`.
4. Merge `develop` into `main`: `git switch main`, `git merge --no-ff develop` with Git's default message. Never squash and never fast-forward.
5. Push `main`: `git push origin main`. This is the push that starts the deploy of the plan, if it has one; when the plan has a Check line, check the deploy as it says before going on.
6. Create the tag on that merge, as the Tag line of the plan says:
   - When `plugins` lists two or more, the repository is a marketplace and each plugin is released on its own: tag with `claude plugin tag <plugin> --push`, which tags `<plugin>--vX.Y.Z` after checking that the plugin's manifest and its marketplace entry agree.
   - In any other repository, the tag is `vX.Y.Z`: create it in its own command (`git tag -a vX.Y.Z -m vX.Y.Z`), check that it exists with `git tag -l vX.Y.Z`, and only then push it (`git push origin vX.Y.Z`).
   - Say that a tag exists only when git shows it.
   - When the Tag line says otherwise, say so and ask before tagging.
7. Create the GitHub release on that tag, titled `<Product> vX.Y.Z`: `gh release create <tag> --title "<Product> vX.Y.Z" --notes-file <file>`. Write the notes of section 7 in a temporary file outside the repository (`mktemp`) and delete it afterwards.
8. Release the fix version in Jira with Release a fix version (`manageJiraProjectVersion`).
9. Log the time in Review and move the release Task to Done with Move an issue (`to Done`).

### In pull request mode

When `Integration` is `pull request`, nothing is merged here: the maintainer merges each pull request on GitHub, always as a merge commit. Steps 3 and 4 become:

3. Run the project's tests; with every test green, log the time in Implement and move the Task to Review. Push the branch (`git push -u origin <branch>`) and open its pull request into `develop`: `gh pr create --base develop --head <branch> --title "<KEY> <Summary>" --body-file <file>`, with the notes of section 7 as its body, written in a temporary file outside the repository (`mktemp`) and deleted afterwards. Without a body, `gh` fails when it has no terminal. Stop and say that the maintainer merges it.
4. Once that pull request is merged (`gh pr view <branch> --json state`), `git switch develop` and `git pull origin develop`, then open the pull request of `develop` into `main`: `gh pr create --base main --head develop --title "<KEY> <Summary>" --body-file <file>`, titled with the key and the Summary of the release Task exactly as in Jira.
   - Its body lists every issue of the fix version in Done, from the search of section 7, one per line: `- [<KEY>](https://<Jira Site>/browse/<KEY>) <Summary>`.
   - Write it in a temporary file outside the repository (`mktemp`) and delete it afterwards.
   - Stop and say that the maintainer merges it.

Step 5 is that merge: `git switch main` and `git pull origin main` once it is merged. The tag and every step after it start only from a `main` that already has it. Never run `gh pr merge` or `git merge` in this mode.

### Resume from the first pending step

A release can stop halfway: a push refused, a test red, a call to Jira that fails. Then stop at that step: say which step failed and what it reported, and leave the release Task out of Done. Never redo a step to get past one that failed.

Every run, before step 1, find where the release is, so it goes on from the first pending step and never repeats one that is done:

- Git: `git fetch origin`, then `python3 ${CLAUDE_SKILL_DIR}/scripts/release_progress.py <repository root> --branch <branch> --version X.Y.Z --tag <tag> --bump-message "<the Bump line, filled in>"`, with `--no-bump` when there is no bump and `--no-branch` when there is no branch. It prints each git step as `done` or `pending` and `next`, the first pending one.
- GitHub: the release exists when `gh release view <tag>` finds it.
- Jira: the fix version is released when List the versions gives `released: true`; the Task's state says which moves are left.

Start at the first step that is not done and go on in order from there.

Each time is logged as in Gemba Code's `implement` and `close`:

1. Read the Task's changelog with Read the changelog (`listJiraIssueChangelogs`), every page.
2. In one command, pass every page on stdin, each as the read returned it, with no temporary file and no list put together by hand: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/state_time.py <state> <<'EOF'` followed by the pages and `EOF`, never copying the estimate. Add `--estimate <originalEstimateSeconds>` when the issue has an original estimate, read with Read an issue.
3. When the script prints `confirm` true, show `started` and `timeSpent` and ask the maintainer before logging; otherwise log without asking. When the maintainer gives another time, log theirs, with the same `started`.
4. When the script says the issue never entered the state, log nothing and say so.

Every push is asked of the maintainer first, as every push of the method.

When the Version line is `none`, there is no bump: step 2 is left out. On the first release the branch still exists for the commit of `## Release`; on later releases there is no branch, so steps 1 to 3 are left out and the Task moves to Implement and Review without a branch.

## Style

- Conversation in the project's `Language`; headings and labels in English.
- No emojis or filler.
