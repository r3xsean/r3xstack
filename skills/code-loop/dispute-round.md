# Dispute round

Run after a round whenever a blocker or should is disputed. Start a fresh `delegate_task` with the reviewer's model and effort and `isolation: "worktree"`, passing the paths to `<scratchpad>/loop-header.md` and the round's review file (`r1-review.md` or `r2-review.md`) instead of re-pasting them, the breaker brief's "Work only in your own checkout" paragraph word for word, and:

```
Settle these disputed findings by reproducing them, not by argument.
<each disputed id and the author's evidence (file path or command output); read each claim and the reviewer's evidence from the review file>
For each, write and run the smallest test or script that shows whether the claimed problem happens, asserting on what the user sees or gets back.
Reply, one line per id: REPRODUCED <id> — <command> and output; REFUTED <id> — <command> and output; or INCONCLUSIVE <id> — what stopped you.
```

Then, for each id:

- REPRODUCED: fix it as SKILL.md §2 says for an agreed finding, keeping the test.
- REFUTED: drop it.
- INCONCLUSIVE: leave the fix out; the finding stays open at its severity, and the final message lists it as an unresolved dispute: the claim, what each side showed, and what stopped the reproduction.

Never ask the user to decide a dispute.
