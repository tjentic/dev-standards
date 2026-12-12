---
name: commits
description: Use when running git add, git commit or git push, writing a commit message, or deciding when to commit or push work.
---

# Commits

Owns commit cadence, staging, messages, and when and how to push.

- Commit each verified chunk of authorized work on a non-default branch without asking.
- Stage by explicit pathspec, one commit per coherent change, using `git add -A` only when the whole tree is one change. Leave scratch logs, build output, editor or agent state and stray lockfiles untracked, and say what you left. Ask before staging an ignored file.
- Write an imperative subject of about 72 characters in the style of the repository's `git log`, and a body giving why and any consequence the diff doesn't show, with real newlines. Take attribution trailers from the tooling or the repository.
- Fix what a hook reports, keeping verification and signing on.
- Push a stable candidate when it needs CI, a handoff or a published checkpoint, batching related fixes into one push. A push is done when the remote branch, and an open PR's head, equal the local head.
- When the remote has new commits, rebase only unpushed work, and stop at unclear conflicts. Force-push only when the user asks. Report an authentication failure instead of retrying it.

```sh
git check-ignore -v <path>   # any output: ask before staging it
test "$(git rev-parse origin/<branch>)" = "$(git rev-parse HEAD)"   # the push is done
```

## Check

Check that each verified chunk is committed by pathspec and pushed when it needs CI, with the remote head equal to the local one.
