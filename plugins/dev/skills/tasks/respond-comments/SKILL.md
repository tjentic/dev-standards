---
name: respond-comments
description: Use to draft replies to reviewers on the user's own pull request, whether acknowledging a change, answering a question, conceding, disagreeing or deferring.
---

# Respond to review comments

Draft replies to reviewers on the user's own pull request. Reviewing someone else's change is `dev:review`.

1. **Read the whole review.** Read the review summary and every inline thread through the review provider, including later pages, and check the stored text when a comment looks cut off. One comment can hold several requests, or a question beside a requested change, so answer every point. Use the live code and the diff to establish what changed before you say it is done.
2. **Keep the reply short.** Default to under 15 words: done, removed, or the precise change. A concession gets one short clause and the change. A disagreement gets the concrete reason and the position, with one option if useful. A deferral names the real follow-up, never an invented ticket.
3. **Say more only when it earns it:** when code moved from the commented place, a direct question needs an answer, an ask stays undone, or the comment is ambiguous. Say plainly what remains outstanding.
4. **Write plainly.** Use plain prose with backticks around identifiers, and no headings, lists, bold, blockquotes, em dashes or wrapping fence. Keep wording and register the user supplied. Give the draft and only the notes needed to explain an unresolved point, and say whether any review point is still unanswered.
5. **Post only on authority for that reply.** A reply is a write, so `github:authority` applies. A request to rewrite or finish the review is not authority to post it, and a reply never resolves threads, approves, requests changes or submits a review. Reply in the thread for an inline comment, and in the pull request conversation for a reply to a review summary.

```text
Comment: "Can these magic numbers be constants?"
Reply:   Done, moved to `OrderLimits`.
Comment: "Why not cache this per request?"
Reply:   It's already cached per request in `OrderReader`; this call reuses it.
```

## Check

Check that every point in the review has a reply, that each reply is short and states the outcome, and that nothing was posted without authority.
