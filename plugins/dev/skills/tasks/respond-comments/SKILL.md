---
name: respond-comments
description: Use to draft replies to reviewers on the user's own pull request, whether acknowledging a change, answering a question, conceding, disagreeing or deferring.
---

# Respond to review comments

Draft replies to reviewers on the user's own pull request. Reviewing someone else's change is `dev:review`.

1. **Read the whole review:** the summary and every inline thread, including later pages, and the stored text of any comment that looks cut off. Answer every point, since one comment can hold several. Check the live code and diff before saying something is done.
2. **Keep each reply short,** under 15 words by default: done, removed, or the precise change. A concession gets one short clause and the change; a disagreement, the concrete reason and position, with one option if useful; a deferral, the real follow-up.
3. **Say more only** when code moved from the commented place, a direct question needs an answer, an ask stays undone or the comment is ambiguous, and say plainly what remains.
4. **Write plain sentences,** with backticks around identifiers, commas instead of em dashes, and no other markup. Keep the user's wording and register. Give the draft with only the notes an unresolved point needs, and say whether any point is unanswered.
5. **Post a reply only with authority for that reply,** as `github:authority` says; a request to rewrite or finish the review is not that authority. Reply in the thread for an inline comment, and in the pull request conversation for a review summary. Leave resolving threads, approving, requesting changes and submitting a review to the user.

```text
Comment: "Can these magic numbers be constants?"
Reply:   Done, moved to `OrderLimits`.
```

## Check

Check that every point has a short reply stating its outcome, and that nothing was posted without authority.
