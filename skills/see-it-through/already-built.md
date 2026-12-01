# A change already built

Disclosed reference for [`see-it-through`](SKILL.md). Read and follow this in place of steps 2 and 3 when the user says the change is already made.

What's built is the approach, and the ship message is the first approval: send no explainer and run no back-and-forth.

- Pin the base: for an unmerged branch, its merge-base with the branch it merges into, taken after its last merge of that branch; once merged, the commit before the change. Ask when it isn't clear. When the change is already merged, the destination is where this run's follow-up commits go; ask when that isn't clear.
- Write the request from the user's words and what the change says of itself (commit messages, PR text), marking what you inferred.
- Find the checks that fail on a worktree of the base and pass on the change, starting with the tests the change already has (run them on the base with only the change's test and harness hunks applied), and write one only for a promised behaviour none of them proves; for a change with no failure to show, such as a speed-up or a refactor, a check of what it promises. Set the tier as step 2 does. Keep as the acceptance baseline, as step 4 keeps it, the fewest of those checks that prove each behaviour the change promises, noting which were written after the change; a check that [tests.md](../make-verifiable/tests.md) keeps as evidence stays out of it. The change's other tests stay open to [simplify.md](simplify.md).
- Write the approach as built in a file: what changed, [design.md](design.md)'s grounding and its structural question answered of what's built, and step 3's failure check.

Then continue at step 4 from showing the reproduction passing, give the code loop that base and that file as its Approach, and answer its findings yourself. The ship message says no explainer was approved, and carries any structural alternative and any finding that changes what the user gets.
