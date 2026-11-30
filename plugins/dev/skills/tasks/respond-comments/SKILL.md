---
name: respond-comments
description: Use to draft replies to reviewers on the user's own pull request, whether acknowledging a change, answering a question, conceding, disagreeing or deferring.
---

# Respond to review comments

Draft replies to reviewers on the user's own pull request. Reviewing someone else's change is `dev:review`.

1. **Read the whole review.** Read the review summary and every inline thread through the review provider, including later pages. Check the stored text when a comment looks cut off. One comment can hold several requests, or a question beside a requested change, so answer every point. Use the live code and the diff to establish what changed before you say it is done. Why: a reply that misses a point leaves the thread open. Source: [TJ Agents `work:respond-comments`](https://github.com/tj-agents/work/blob/4a05cc53dd081d25c48f3e787b899f2979da65c4/.agents/work/utility/respond-comments/SKILL.md).
2. **Keep the reply short.** Default to under 15 words: done, removed, or the precise change. A concession gets one short clause and the change. A disagreement gets the concrete reason and the position, with one option if useful, and no defensive tail. A deferral names the real follow-up, never an invented ticket. Why: the diff shows what changed, and the reviewer needs the outcome. Source: [TJ Agents `work:respond-comments`](https://github.com/tj-agents/work/blob/4a05cc53dd081d25c48f3e787b899f2979da65c4/.agents/work/utility/respond-comments/SKILL.md).
3. **Say more only when it earns it.** Extra length is right when code moved from the commented place, when a direct question needs an answer, when an ask stays undone, or when the comment is ambiguous. Say plainly what remains outstanding. Do not narrate why each accepted change was made. Source: [TJ Agents `work:respond-comments`](https://github.com/tj-agents/work/blob/4a05cc53dd081d25c48f3e787b899f2979da65c4/.agents/work/utility/respond-comments/SKILL.md).
4. **Write plainly.** Use plain prose with backticks around identifiers, and no headings, lists, bold, blockquotes, em dashes or wrapping fence. Keep wording and register the user supplied, and do not manufacture typos. Give the draft and only the notes needed to explain an unresolved point, and say whether any review point is still unanswered. Source: [TJ Agents `work:respond-comments`](https://github.com/tj-agents/work/blob/4a05cc53dd081d25c48f3e787b899f2979da65c4/.agents/work/utility/respond-comments/SKILL.md).
5. **Post only on authority for that reply.** A reply is a write, so `github:authority` applies. A request to rewrite or finish the review is not authority to post it. Do not resolve threads, approve, request changes or submit a review as a side effect. Reply in the thread for an inline comment, and in the pull request conversation for a reply to a review summary. Why: the reply goes out under the user's name. Source: [TJ Agents `work:respond-comments`](https://github.com/tj-agents/work/blob/4a05cc53dd081d25c48f3e787b899f2979da65c4/.agents/work/utility/respond-comments/SKILL.md) (posting).

```text
Comment: "Can these magic numbers be constants?"
Reply:   Done, moved to `OrderLimits`.
Comment: "Why not cache this per request?"
Reply:   It's already cached per request in `OrderReader`; this call reuses it.
```

## Check

Check that every point in the review has a reply, that each reply is short and states the outcome, and that nothing was posted without authority.
