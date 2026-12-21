---
name: review
description: Move an issue from Implement to Review once the tests of the change are green, and review it there, running the full suite once.
when_to_use: Use when someone says "revisa", "revisemos" or "review" followed by an issue key. Also use when the issue is in any other state, Done included, even when you already know its state, to say which state it is in and stop; when the same request also says cierra, review goes first.
effort: medium
argument-hint: "[issue-key]"
arguments: [key]
allowed-tools:
  - Read
  - Grep
  - Glob
  - Bash(git diff *)
  - Bash(git log *)
  - Bash(git rev-parse *)
  - Bash(python3 ${CLAUDE_PLUGIN_ROOT}/scripts/state_time.py *)
  - Bash(python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gemba_block.py)
---

# Review an issue

You take one issue that is in Implement, move it to Review and review it. You never merge anything: merging and Done belong to the maintainer's decision, afterwards.

## 1. Find the project

The `## Gemba` block of the project's `CLAUDE.md` arrives already loaded:

!`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gemba_block.py`

When the request already gives the block, use it as it is. When the block above is empty, run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gemba_block.py` yourself once; when it prints nothing too, the project has no block. Take from it: `Jira Project`, `Integration`, `Language`, `Tests` and `Related tests`.

If it is missing, propose running `setup` first and stop. Use its `Jira Site` as the `cloudId` of every call; only when the block has none, get it once with `getAccessibleAtlassianResources` and propose running `setup` to add it. Every call to Jira is the one written in `../../references/jira-calls.md`, with its `fields` and `responseFields`. Talk with the person in `Language`.

Every `git push` of this skill is authorized once, in the question the hook asks; a clean review in `pull request` mode already decided it, so never ask for it in your text before running it. When the maintainer declines it in the hook, nothing is pushed: do not retry it with another command, remote or tool; stop there and say what was left unpushed.

## 2. Move the issue to Review

The issue is `$key`, the key passed to the skill; when that is empty, it is the key the person named. Read the issue with Read an issue (`getJiraIssue`), which includes its links. Only an issue in Implement is reviewed: if it is in any other state, Done included, do not move it, say which state it is in and stop, and do not go on to close it either. Then:

- If it is an Epic, review it as in section 7; if it is a Spike, as in section 8.
- Otherwise run the tests of the change with the `Related tests` command of the block and the files the branch changes (`git diff --name-only develop...<branch>`), and then the layout validator. The full suite runs once, later, as in section 3.
- When the block has no `Related tests` command, or it is `none`, say it once and run no tests here: the full suite of section 3 covers the change, and it still runs only once.
- Read the `## Code layout` section of the project's `CLAUDE.md` and find its validator command. With the tests green, run it, unless it is the same command as `Tests`: then it is the full suite, which runs once, in section 3, and a failure there returns the issue to Implement, as in section 4. If the validator fails, the issue stays in Implement, as with a failing test: say what the validator reports and stop.
- A `CLAUDE.md` with no `## Code layout` section, or one that has no validator command: say that the project has no validator command, run nothing and go on with the review. It does not block the issue.
- If the tests of the change and the validator pass, move the issue to Review with Move an issue (`transitionJiraIssue`, `transitionName`: `to Review`). Then move its Epic, as in `../../references/epic-moves.md`.
- If a test fails, the issue stays in Implement: say which test fails and stop.

## 3. Review the diff

Once the issue is in Review, review what was built against what was agreed. Read the diff of the branch against `develop` (`git diff develop...<branch>`) and its commits (`git log develop..<branch>`).

- Per criterion: say whether it is met, with the evidence, the test or the code that shows it. Do it for every criterion of the issue, never only for the ones that fail. A criterion that is itself wrong or incomplete is not edited: say so, and once the maintainer decides, leave the gap and the decision as a `Contract gap` comment, from `../../references/comment-templates.md`, with Comment on an issue (`addOrEditJiraIssueComment`).
- Commit by commit: compare the real commits, in order, against the list of commits planned in `implement`. Name each planned commit and say whether the real one matches it, is missing or is extra. If you do not have the planned list because the plan was made in another session, ask the maintainer for it: never invent one, and say that this comparison could not be done.

When the contract agent runs, as in Code reviews of the change, do not judge the criteria or the commits yourself, not even before launching it: their verdict and its evidence are the ones of its report. You judge them only for a change that launches no contract agent.

### New files against the layout

Every new file of the branch must follow the project's layout, so the repository does not get disordered issue after issue. List the files the branch adds or renames with `git diff --name-status --diff-filter=AR develop...<branch>`; for a renamed file the new path counts. Modified files are not reviewed against the layout. Read the `## Code layout` section of the project's `CLAUDE.md` and check each of those files against the lines of that section, such as its components with their type and path.

- A file whose kind the layout covers but that is in the wrong place or has the wrong name is outside the layout: name the file and where the layout says it should go. The issue does not pass: it goes back to Implement, as in section 4.
- A file whose kind the layout does not cover: name the file and propose the line of `## Code layout` that would cover it, with the name, type (`domain` or `technical`) and path of its component, never by eye; do not write it, since the maintainer decides whether to add it. A file the layout does not cover does not block the issue.
- A project with no `## Code layout` section in its `CLAUDE.md`: say so and check nothing. Never invent a layout, not even a common one for the stack. The missing layout does not block the issue.

### Code reviews of the change

Choose which code reviews to run by the size and the risk of the change, so quality is checked without spending reviews where they add nothing. Read the files of the diff (`git diff --name-only develop...<branch>`) and its size (`git diff --shortstat develop...<branch>`).

- A change that only touches docs (Markdown and documentation folders), skills (`SKILL.md` and their assets) or behavior checked by evals (the `evals` folders) launches no code review and no contract agent. Say that this is verified with evals or another mechanism.
- A small code change of low risk may launch none of them. Small is a few lines; low risk is that it touches none of auth, permissions, money, personal data, migrations, dependencies, deploy or any other security-sensitive path. Say why no review was launched.
- Before launching `/security-review`, check that `origin/HEAD` exists (`git rev-parse --verify --quiet origin/HEAD`): `/security-review` compares the branch against it and fails without it. When it is missing, tell the maintainer once that the security review needs it and that `git remote set-head origin develop` creates it, a local ref that pushes nothing, and run it with their yes. Without that yes, launch `/code-review` and the contract agent without it and say in the report that the security review did not run and why.
- Any other code change that review decides to review launches `/code-review`, `/security-review` and the agent `gemba-code:contract-review` in the same turn, in parallel. The level of `/code-review` is chosen by the size and the risk of the change: `low`, `medium`, `high` or `xhigh`, never `max` or `ultra`, which only the person launches. Say what was launched and why.
- The agent judges the contract apart from this session: hand it the criteria of the issue, the diff of the branch (`git diff develop...<branch>`), its real commits and the planned commits of `implement`, and never your own verdict on any of them.
- When the agent answers, show the maintainer the three parts of its report, each with its evidence: whether a test really proves each criterion, the code no criterion asks for and whether the commits follow the plan. The code no criterion asks for is for the maintainer's decision: list it, and it does not block the issue.
- A criterion the agent reports as `Not proved` is a criterion not met, even when the code does what it asks: the issue goes back to Implement, as in section 4, naming the criterion and the test it lacks, and it never reaches `close`.
- When the agent fails or does not finish, stop the review there: say that the contract agent failed and what it reported, leave the issue in Review, and never judge the contract yourself in its place. The review goes on when the maintainer asks for it again.
- Each finding is fixed or discarded with its reason. A real finding is fixed in Review, on the same branch, with its test and a one-line commit (folded into the commit it corrects if that is not pushed yet); this exception is only for findings, an unmet criterion still goes back to Implement. A fix that does not fit a small commit sends the issue back to Implement, as in section 4. A finding that is not real is discarded and its reason written down. The report lists every finding with what was done.
- Before fixing a real finding, name its cause and the piece where it is produced, and fix it there, not where it shows. When the code of the change itself produces the case, rejecting, hiding or skipping the case is not a fix: the code that produces it is what changes. The report gives the cause and that piece for each real finding.
- The fix of a real finding follows red, green, like a criterion: write its test and see it fail because of that finding, then write the code, then commit both together. Fix one finding at a time, never several in one batch: a test written after its fix may pass without it.
- With the findings resolved, run the full suite once, with the `Tests` command of the block. Never run `/simplify`: the contract agent takes its place, and `/code-review` and `/security-review` still run. When no code review was launched, the full suite runs at this same point. It runs once per review, never again in the same review. If a test of the full suite fails, the issue goes back to Implement, as in section 4, naming the test: the issue does not pass if any test fails.

## 4. Return an unmet criterion to Implement

If a criterion is not met, a new file is outside the layout or a test fails after the code reviews, the review ends here. What is not met is corrected in Implement, never inside Review:

1. Move the issue back to Implement with Move an issue (`transitionJiraIssue`, `transitionName`: `to Implement`). Then move its Epic, as in `../../references/epic-moves.md`.
2. Name the criterion that is missing and say what is missing from it, the file that is outside the layout and where the layout says it should go, or the test that fails.
3. Log the real time worked in Review on the issue with Log the time (`addOrEditJiraIssueWorklog`):
   1. Read the issue's changelog with Read the changelog (`listJiraIssueChangelogs`), every page.
   2. In one command, pass every page on stdin, each as the read returned it, with no temporary file and no list put together by hand: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/state_time.py Review <<'EOF'` followed by the pages and `EOF`. Add `--estimate <originalEstimateSeconds>` when the issue has an original estimate, read with Read an issue.
   3. The script takes the last stretch the issue spent in Review, the one still open or the one that just closed, which is the one not logged yet, and prints `started` and `timeSpent`: log those two values, never the estimate.
   4. When the script prints `confirm` true, show `started` and `timeSpent` and ask the maintainer before logging; otherwise log without asking. When the maintainer gives another time, log theirs, with the same `started`.
   5. When the script says the issue never entered the state, log nothing and say so.
   6. Tell the person the time you logged, so they can correct it.
4. Report as in "The report of a review that does not pass" of `../../references/review-report.md`: its Next step is the work in Implement.

## 5. Open the pull request

Only when `Integration` is `pull request` and every criterion is met, so the review comes out clean. In `merge` mode, go on to section 6. An unmet criterion went back to Implement in section 4 and nothing is pushed; an Epic or a Spike never opens a pull request.

1. Look for the pull request of the branch: `gh pr list --head <branch> --state open --json number,url,body,reviews`.
   - With one open: first check it as in `../../references/pull-request-checks.md`; when a check failed, the issue went back to Implement there and the review ends. Otherwise push the branch (`git push -u origin <branch>`), which updates it, and never open another. Write the new body from its current one, changing only the rows and lines whose fact changed in this review, as in step 2, and keep every other word as it is. Skip the next two steps.
     - When something changed, update it with `gh pr edit <number> --body-file <file>` and leave the `Review updated` comment of `../../references/pull-request-comments.md`, whose `Changes` says what changed, with `gh pr comment <number> --body-file <file>`.
     - When nothing changed, edit nothing and comment nothing, and say so in the report.
     - For each person whose latest review is `CHANGES_REQUESTED`, ask for their review again: `gh pr edit <number> --add-reviewer <login>`.
   - With none open: `gh pr list --head <branch> --state all --json number,state,url`. When it gives one closed or merged, push nothing, open no other and edit nothing: say its state with its link, and that what follows is the maintainer's decision. Stop there.
   - With none at all: push the branch, `git push -u origin <branch>`, and go on.
2. Write the body in a temporary file outside the repository (`mktemp`) from `assets/pull-request.md`, with its headings in English exactly as the asset has them, and delete the file afterwards. Remove a section that has nothing; Criteria always has content.
   - Under Criteria, the table of "The report of a close" of `../../references/review-report.md`, one row per criterion with its verdict and evidence from section 3.
   - Under For the maintainer's decision, what the criteria do not cover, a new file the layout does not cover with the `## Code layout` line proposed for it, the findings of the code reviews and what was done with each, and any commit of the comparison that is missing or extra.
   - Under Checks, after Criteria, `Not verified:` and what no test shows.
3. Open the pull request: `gh pr create --base develop --head <branch> --title "<KEY> <Summary>" --body-file <file>`. The title is the issue's key and its Summary exactly as in Jira.

Without the GitHub CLI or the remote, write the commands and the body you would use and say that nothing was pushed.

## 6. Report and stop

If every criterion is met, report as in "The report of a clean review" of `../../references/review-report.md`, with no table; when the same request also says to close the issue, `close` reports it, with the table.

In `pull request` mode, the table lives in the body of the pull request and is not repeated in the report: give the link of the pull request, the Next step and, for the maintainer to run, the merge command `gh pr merge <number> --merge --body ""`, which leaves in the history only the title line GitHub proposes, with no body. Never run it. Integrate nothing: do not merge and do not move the issue to Done; the only push is the branch of the pull request in section 5. The issue stays in Review until the maintainer says to close it.

Checks always names Not verified, after the table when there is one, in `merge` mode too: what no test shows, whether it was checked by hand or is still pending, as the pull request says it in `pull request` mode. When there is nothing, say so in one line. Say that something passes or is met only of what was run in this review; anything not run is named there as not verified, never as done.

## 7. Review an Epic

An Epic has no branch, no tests and no diff: it is done through its children. List them with Search issues (`searchJiraIssuesUsingJql`, `parent = <KEY>`).

- If every child is Done or Cancelled, move the Epic to Review with Move an issue (`transitionJiraIssue`, `transitionName`: `to Review`) and report that its children are finished.
- If any child is not, the Epic stays in Implement: name each child that is not finished and its state, and stop.

## 8. Review a Spike

A Spike has no tests and no criteria to diff: it is reviewed on whether what it tested can be reproduced. Move it to Review with Move an issue (`transitionJiraIssue`, `transitionName`: `to Review`), then:

1. Run its test again in its worktree (`.claude/worktrees/<KEY>-<slug>`), with the steps its findings page documents.
2. Compare the result with the answer of the findings page and say whether it is reproducible: the same answer comes out, or it does not.
3. Read the findings page against the Spike's Done when and say whether each point is covered.

If it is not reproducible, return it to Implement and log the Review time, as in section 4. Otherwise report the result and stop, as in section 6: merging is never part of a Spike.
