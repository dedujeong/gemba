# Move the Epic of an issue

An Epic follows its children: each time a child is taken, reviewed, returned or closed, its Epic may move too, so the board says where each Epic is without moving it by hand. Read this file right after the child itself moved.

1. Only an issue with a `parent` moves its Epic, read from the `fields.parent.key` of Read an issue. An issue with no Epic moves no other issue: skip the rest.
2. Read the Epic with Read an issue (`getJiraIssue`), for its state.
3. List its children with Search issues (`parent = <Epic KEY> ORDER BY Rank`), every page.
4. In one command, pass every page on stdin, each as the read returned it: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/epic_move.py --epic "<state of the Epic>" <<'EOF'` followed by the pages and `EOF`. It prints the moves of the Epic, in order, or `[]`.
5. Make each move it prints, in order, with Move an issue (`transitionJiraIssue`, `transitionName` as printed). Never move the Epic by your own reading of its children, and never cancel it: cancelling an Epic is the maintainer's decision.
6. In the report, say the state the Epic moved to, with its key (`GEMBA-12 pasó a Implement`). When it printed `[]`, say nothing about the Epic.
