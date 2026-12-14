"""The long options git knows for each subcommand the hook rules read, so the parser can read a unique prefix
of one (`--ont` for `--onto`) and the value of one that takes it as git does.

Generated from git 2.47.3 by `scripts/generate_git_long_options.py`, which runs
`git <subcommand> --git-completion-helper-all`. `LONG_OPTIONS` are all its long options, without the `=`;
`VALUE_OPTIONS` the ones git marks with `=`, which take a value. Regenerate it when the release raises the
git it is tested on.
"""

LONG_OPTIONS = {
    "am": frozenset("""
        --3way --abort --allow-empty --binary --committer-date-is-author-date --continue --directory --empty
        --exclude --gpg-sign --ignore-date --ignore-space-change --ignore-whitespace --include --interactive
        --keep --keep-cr --keep-non-patch --message-id --no-3way --no-binary
        --no-committer-date-is-author-date --no-directory --no-exclude --no-gpg-sign --no-ignore-date
        --no-ignore-space-change --no-ignore-whitespace --no-include --no-interactive --no-keep --no-keep-cr
        --no-keep-non-patch --no-message-id --no-patch-format --no-quiet --no-rebasing --no-reject
        --no-rerere-autoupdate --no-resolvemsg --no-scissors --no-signoff --no-utf8 --no-verify
        --no-whitespace --patch-format --quiet --quit --quoted-cr --rebasing --reject --rerere-autoupdate
        --resolved --resolvemsg --retry --scissors --show-current-patch --signoff --skip --utf8 --verify
        --whitespace
    """.split()),
    "branch": frozenset("""
        --abbrev --all --color --column --contains --copy --create-reflog --delete --edit-description --force
        --format --ignore-case --list --merged --move --no-abbrev --no-color --no-column --no-contains
        --no-copy --no-create-reflog --no-delete --no-edit-description --no-force --no-format --no-ignore-case
        --no-list --no-merged --no-move --no-omit-empty --no-points-at --no-quiet --no-recurse-submodules
        --no-set-upstream --no-set-upstream-to --no-show-current --no-sort --no-track --no-unset-upstream
        --no-verbose --omit-empty --points-at --quiet --recurse-submodules --remotes --set-upstream
        --set-upstream-to --show-current --sort --track --unset-upstream --verbose --with --without
    """.split()),
    "checkout": frozenset("""
        --conflict --detach --force --guess --ignore-other-worktrees --ignore-skip-worktree-bits --merge
        --no-conflict --no-detach --no-force --no-guess --no-ignore-other-worktrees
        --no-ignore-skip-worktree-bits --no-merge --no-orphan --no-overlay --no-overwrite-ignore --no-patch
        --no-pathspec-file-nul --no-pathspec-from-file --no-progress --no-quiet --no-recurse-submodules
        --no-track --orphan --ours --overlay --overwrite-ignore --patch --pathspec-file-nul
        --pathspec-from-file --progress --quiet --recurse-submodules --theirs --track
    """.split()),
    "cherry-pick": frozenset("""
        --abort --allow-empty --allow-empty-message --cleanup --commit --continue --edit --empty --ff
        --gpg-sign --keep-redundant-commits --mainline --no-allow-empty --no-allow-empty-message --no-cleanup
        --no-commit --no-edit --no-ff --no-gpg-sign --no-keep-redundant-commits --no-mainline
        --no-rerere-autoupdate --no-signoff --no-strategy --no-strategy-option --quit --rerere-autoupdate
        --signoff --skip --strategy --strategy-option
    """.split()),
    "commit": frozenset("""
        --ahead-behind --all --allow-empty --allow-empty-message --amend --author --branch --cleanup --date
        --dry-run --edit --file --fixup --gpg-sign --include --interactive --long --message --no-ahead-behind
        --no-all --no-allow-empty --no-allow-empty-message --no-amend --no-author --no-branch --no-cleanup
        --no-date --no-dry-run --no-edit --no-file --no-fixup --no-gpg-sign --no-include --no-interactive
        --no-long --no-message --no-null --no-only --no-patch --no-pathspec-file-nul --no-pathspec-from-file
        --no-porcelain --no-post-rewrite --no-quiet --no-reedit-message --no-reset-author --no-reuse-message
        --no-short --no-signoff --no-squash --no-status --no-template --no-untracked-files --no-verbose
        --no-verify --null --only --patch --pathspec-file-nul --pathspec-from-file --porcelain --post-rewrite
        --quiet --reedit-message --reset-author --reuse-message --short --signoff --squash --status --template
        --trailer --untracked-files --verbose --verify
    """.split()),
    "merge": frozenset("""
        --abort --allow-unrelated-histories --autostash --cleanup --commit --continue --edit --ff --ff-only
        --file --gpg-sign --into-name --log --message --no-abort --no-allow-unrelated-histories --no-autostash
        --no-cleanup --no-commit --no-continue --no-edit --no-ff --no-gpg-sign --no-into-name --no-log
        --no-message --no-overwrite-ignore --no-progress --no-quiet --no-quit --no-rerere-autoupdate
        --no-signoff --no-squash --no-stat --no-strategy --no-strategy-option --no-summary --no-verbose
        --no-verify --no-verify-signatures --overwrite-ignore --progress --quiet --quit --rerere-autoupdate
        --signoff --squash --stat --strategy --strategy-option --summary --verbose --verify
        --verify-signatures
    """.split()),
    "pull": frozenset("""
        --all --allow-unrelated-histories --append --autostash --cleanup --commit --deepen --depth --dry-run
        --edit --ff --ff-only --force --gpg-sign --ipv4 --ipv6 --jobs --keep --log --negotiation-tip --no-all
        --no-allow-unrelated-histories --no-append --no-autostash --no-cleanup --no-commit --no-deepen
        --no-depth --no-dry-run --no-edit --no-ff --no-force --no-gpg-sign --no-ipv4 --no-ipv6 --no-jobs
        --no-keep --no-log --no-negotiation-tip --no-progress --no-prune --no-quiet --no-rebase
        --no-recurse-submodules --no-server-option --no-set-upstream --no-shallow-exclude --no-shallow-since
        --no-show-forced-updates --no-signoff --no-squash --no-stat --no-strategy --no-strategy-option
        --no-summary --no-tags --no-update-shallow --no-upload-pack --no-verbose --no-verify
        --no-verify-signatures --progress --prune --quiet --rebase --recurse-submodules --refmap
        --server-option --set-upstream --shallow-exclude --shallow-since --show-forced-updates --signoff
        --squash --stat --strategy --strategy-option --summary --tags --unshallow --update-shallow
        --upload-pack --verbose --verify --verify-signatures
    """.split()),
    "push": frozenset("""
        --all --atomic --branches --delete --dry-run --exec --follow-tags --force --force-if-includes
        --force-with-lease --ipv4 --ipv6 --mirror --no-all --no-atomic --no-branches --no-delete --no-dry-run
        --no-exec --no-follow-tags --no-force --no-force-if-includes --no-force-with-lease --no-mirror
        --no-porcelain --no-progress --no-prune --no-push-option --no-quiet --no-receive-pack
        --no-recurse-submodules --no-repo --no-set-upstream --no-signed --no-tags --no-thin --no-verbose
        --no-verify --porcelain --progress --prune --push-option --quiet --receive-pack --recurse-submodules
        --repo --set-upstream --signed --tags --thin --verbose --verify
    """.split()),
    "rebase": frozenset("""
        --abort --allow-empty-message --apply --autosquash --autostash --committer-date-is-author-date
        --continue --edit-todo --empty --exec --ff --force-rebase --fork-point --gpg-sign --ignore-date
        --ignore-whitespace --interactive --keep-base --keep-empty --merge --no-allow-empty-message
        --no-autosquash --no-autostash --no-committer-date-is-author-date --no-exec --no-ff --no-force-rebase
        --no-fork-point --no-gpg-sign --no-ignore-date --no-ignore-whitespace --no-keep-base --no-keep-empty
        --no-onto --no-preserve-merges --no-quiet --no-reapply-cherry-picks --no-rebase-merges
        --no-rerere-autoupdate --no-reschedule-failed-exec --no-reset-author-date --no-root --no-signoff
        --no-stat --no-strategy --no-strategy-option --no-update-refs --no-verbose --no-verify --no-whitespace
        --onto --preserve-merges --quiet --quit --reapply-cherry-picks --rebase-merges --rerere-autoupdate
        --reschedule-failed-exec --reset-author-date --root --show-current-patch --signoff --skip --stat
        --strategy --strategy-option --update-refs --verbose --verify --whitespace
    """.split()),
    "revert": frozenset("""
        --abort --cleanup --commit --continue --edit --gpg-sign --mainline --no-cleanup --no-commit --no-edit
        --no-gpg-sign --no-mainline --no-reference --no-rerere-autoupdate --no-signoff --no-strategy
        --no-strategy-option --quit --reference --rerere-autoupdate --signoff --skip --strategy
        --strategy-option
    """.split()),
    "switch": frozenset("""
        --conflict --create --detach --discard-changes --force --force-create --guess --ignore-other-worktrees
        --merge --no-conflict --no-create --no-detach --no-discard-changes --no-force --no-force-create
        --no-guess --no-ignore-other-worktrees --no-merge --no-orphan --no-overwrite-ignore --no-progress
        --no-quiet --no-recurse-submodules --no-track --orphan --overwrite-ignore --progress --quiet
        --recurse-submodules --track
    """.split()),
    "tag": frozenset("""
        --annotate --cleanup --color --column --contains --create-reflog --delete --edit --file --force
        --format --ignore-case --list --local-user --merged --message --no-annotate --no-cleanup --no-color
        --no-column --no-contains --no-create-reflog --no-edit --no-file --no-force --no-format
        --no-ignore-case --no-local-user --no-merged --no-omit-empty --no-points-at --no-sign --no-sort
        --omit-empty --points-at --sign --sort --trailer --verify --with --without
    """.split()),
}

VALUE_OPTIONS = {
    "am": frozenset("""
        --directory --empty --exclude --include --patch-format --quoted-cr --resolvemsg --whitespace
    """.split()),
    "branch": frozenset("""
        --format --points-at --set-upstream-to --sort
    """.split()),
    "checkout": frozenset("""
        --conflict --orphan --pathspec-from-file
    """.split()),
    "cherry-pick": frozenset("""
        --cleanup --empty --mainline --strategy --strategy-option
    """.split()),
    "commit": frozenset("""
        --author --cleanup --date --file --fixup --message --pathspec-from-file --reedit-message
        --reuse-message --squash --template --trailer
    """.split()),
    "merge": frozenset("""
        --cleanup --into-name --message --strategy --strategy-option
    """.split()),
    "pull": frozenset("""
        --cleanup --deepen --depth --negotiation-tip --refmap --server-option --shallow-exclude
        --shallow-since --strategy --strategy-option --upload-pack
    """.split()),
    "push": frozenset("""
        --exec --push-option --receive-pack --recurse-submodules --repo
    """.split()),
    "rebase": frozenset("""
        --empty --exec --onto --strategy --strategy-option --whitespace
    """.split()),
    "revert": frozenset("""
        --cleanup --mainline --strategy --strategy-option
    """.split()),
    "switch": frozenset("""
        --conflict --create --force-create --orphan
    """.split()),
    "tag": frozenset("""
        --cleanup --file --format --local-user --message --sort --trailer
    """.split()),
}
