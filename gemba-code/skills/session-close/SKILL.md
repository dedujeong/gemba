---
name: session-close
description: Close a work session by saving its state to a handoff in `.gemba/sessions`, so another session can continue where this one stopped: the version, the issue in progress, what was done, what is pending, what was decided and the next step. The handoffs stay out of git. Use when someone says "cierra la sesión", "termino por hoy", "guarda el estado de la sesión" or "session close".
---

# Close the session

You save where the session stands, so the next one continues without the conversation. Jira and the code stay the source of the facts: the handoff only holds the picture of this session. It is a local file and never enters the repository.

## 1. Find the project

Read the `## Gemba` section of the project's `CLAUDE.md`: `Jira Project`, `Integration` and `Language`.

- If it is missing, propose running `setup` first and stop.
- Use its `Jira Site` as the `cloudId` of every call; only when the block has none, get it once with `getAccessibleAtlassianResources` and propose running `setup` to add it.
- Every call to Jira is the one written in `../../references/jira-calls.md`, with its `fields` and `responseFields`.
- Every call to Confluence is the one written in `../../references/confluence-calls.md`, with its `inputs` and `responseFields`.
- Talk with the person in `Language`, and write the content of the handoff in it; its headings stay in English.

## 2. Keep the handoffs out of git

The handoffs live in `.gemba/sessions/` of the main working tree: the directory that holds the one `git rev-parse --git-common-dir` returns, never the worktree of a Spike, which is removed when the Spike closes.

Before writing a handoff, run `python3 ${CLAUDE_SKILL_DIR}/scripts/ensure_ignored.py <main working tree>/.gitignore ".gemba/sessions/" "Session handoffs written by session-close, one per session"`. It adds the section only when the pattern is not there, shaped like the others of the file: a blank line after the last section, a comment that says what is ignored and the pattern. Never edit the `.gitignore` by hand. Run it every time: when the pattern is already there it changes nothing.

## 3. Gather the state

Read the facts now, never from memory:

- the current branch and, when its name carries an issue key, the issue with Read the state of an issue (`getJiraIssue`): key, summary and state;
- the commits of the branch that are not in `develop` (`git log develop..HEAD`) and what the working tree has uncommitted (`git status --short`);
- the fix version of the issue with List the versions (`getJiraProjectVersions`): name, start date and release date.

What only the conversation knows is yours to summarize: what was decided and why, what was left half done, what is still open and what comes next. Write only what happened in this session; never invent. Without a connection to Jira, say so in the Version section and write the rest from git.

### Check the Story Map

Only when the session has an open fix version: the one of the issue in progress or, with no issue in progress, the earliest unreleased version of List the versions (`getJiraProjectVersions`). The check compares the Story Map of the product with the issues of that version, and reads the board only when Jira changed since the last check. A patch version, whose third number is not 0 (`v0.3.1`), never touches the Story Map: skip the check.

The last check is the date of the `Checked:` line in the `## Story Map` section of the latest handoff that has one, among those of `.gemba/sessions/`. Ask Jira with Search changed issues of a version (`searchJiraIssuesUsingJql`): the issues of the version created or moved to another state since that date, with only their key, state and fix version. When there is a last check and the search returns no issue, the check ends here: do not read the board, and the new handoff keeps that same date. With no last check, the board is read.

The comparison is done by `compare_story_map.py`, a script of Gemba Product:

- Look for it in the highest version folder of `~/.claude/plugins/cache/*/gemba-product/`, under `skills/story-map/scripts/`, and, in a working copy of the plugins, at `../../../gemba-product/skills/story-map/scripts/compare_story_map.py` from this skill's folder.
- Run it by the absolute path where you found it, written below as `<path of compare_story_map.py>`.
- When it is in neither place, say that the check needs Gemba Product and write the handoff without it.
- Without a connection to Confluence, say that the Story Map could not be read and write the handoff without the check.

1. Find the board of the product: its name is the fix version without ` vX.Y.Z` (`Taller v0.2.0` is `Taller`). Search the boards with Search content (`searchConfluence`), `space = "<Confluence Space>" AND type = whiteboard AND title ~ "Story Map"`, and take the one whose title starts with the product name, or the one titled just `Story Map` when no title names it.
2. Read the board once with Read a whiteboard (`getConfluenceContent`, `content_format: svg`) and save the SVG exactly as it comes to a temporary file, `<board>`.
3. List its cards with `python3 <path of compare_story_map.py> <board> --keys`.
4. Read the issues of the version and of those cards with Read the issues of the board (`searchJiraIssuesUsingJql`), and save them to a temporary file, `<issues>`. When the board has no card, the search has only the version.
5. Run `python3 <path of compare_story_map.py> <board> <issues> --version "<version>"`. It names the row of the version and each difference: a Story of the version with no card (`missing-card`), the card of a Done issue still in Later (`done-in-later`), and a card of the version outside its row (`outside-row`). The script decides the differences, never you. When it gives no row, because no card of the version is on the board, ask the maintainer which row is the version's and run it again with `--row "<row>"`.

When the script gives no difference, say so in one line, with the version and its row, and ask nothing. Otherwise, show each difference on its own line: the issue, what is wrong and the fix you propose. A card outside the row of the version, or a Done card still in Later, moves to the row the script names, in its same column. A Story with no card gets one in that row: ask in the same message the task whose column its card takes, among the tasks of the board. A difference whose row is not the version's is named and not fixed. Then ask once whether to fix them.

Write nothing on the board until the maintainer says yes. With the yes:

1. The board may have changed while you waited: read the board again, save it to `<board>` and run the comparison on it. When its differences are not the ones shown, show them and ask again.
2. Write the patch from that reading with `python3 <path of compare_story_map.py> <board> <issues> --version "<version>" --patch --site "https://<Jira Site>"`, adding `--task "<KEY>=<task>"` for each Story with no card.
3. Apply the patch once with Patch a whiteboard (`updateConfluenceContent`), right after the reading it was built from.
4. Then read the board again and run the comparison on that reading: it must give no difference of the row of the version. Say what it gives.

With a no, the board stays as it is and the handoff names the differences in Pending.

The date of the check is kept only in the handoff, never on the board or in Jira: the `Checked:` line of its `## Story Map` section, as `yyyy-MM-dd HH:mm`.

- A board read now gives the date of now, when it has no difference or its differences were fixed.
- When the maintainer declined a fix, keep the date of the last check, so the next session reads the board again.
- A check that ended after the Jira search keeps the date of the last check.
- A check that did not run, for a patch version or for lack of a version, of Gemba Product or of a connection, also keeps the date of the last check, or `none` when there is none.

## 4. Write the handoff

Write it to `.gemba/sessions/<YYYY-MM-DDTHH-MM-SS>.md`, with the local time (`date +%Y-%m-%dT%H-%M-%S`) and without `:`, so every session has its own file. Create the folder if it does not exist and never overwrite another handoff.

```
# Session <date and time>

## Version
The fix version with its start and release dates.

## Work in progress
The issue with its key, summary and state, and its branch. `none` when no issue is in progress.

## Done this session
The commits of the branch, one per line.

## Pending
What was left half done, and the changes not committed.

## Decisions
What was decided in the conversation and is not in Jira or the code, with its reason.

## Next step
One option: the one you would take first, with the reason. Never a list.

## Story Map
Checked: <yyyy-MM-dd HH:mm of the last check>
```

Fill every section; write `none` where there is nothing. If you cannot write files, put the whole handoff in the reply and say that nothing was written.

## 5. Offer to back up the branch

Only when `Integration` is `pull request` and the current branch is not a Spike's. In `merge` mode work branches are never pushed, so offer nothing.

Check whether the branch has commits that `origin` does not have: `git rev-list --count @{u}..HEAD`, or, when the branch has no upstream yet, that `git ls-remote --exit-code --heads origin <branch>` finds nothing. If it has any, offer to push the branch as a backup, so the work does not depend on this machine. Push it with `git push -u origin <branch>` only if the person says yes, and open no pull request: that is `review`'s job, once the review comes out clean. Once pushed, a correction to a pushed commit is a new commit, not a fixup. Say that when you offer.

## 6. Report

Report the path of the handoff and, in one line per section, what it says. Say that `.gemba/sessions` is ignored by git, checking that `git status` does not list it. Commit nothing.

## Style

- Conversation in the project's `Language`; headings and labels in English.
- No emojis or filler.
