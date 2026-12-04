---
name: code-loop
description: Use when the user says "code loop with" a model, or another skill asks for a code loop.
---

Review a code change with another model in 1 round (plus at most 1 follow-up round when a fix reworks the approach): a reviewer reads the change, and a breaker tries to break it with tests. Keep each fix the smallest that resolves its finding, and push back with evidence when a finding is wrong.

## 1. Brief the reviewer and the breaker

The reviewer and the breaker are the newest model, in `orchestrator_capabilities`, of the family the user or the calling skill names (`sol`, `opus`, …), at the effort they name; set no other model option. A provider alone (`gpt`, `claude`) names no family. If the family or effort is missing, ask for it and do nothing else until they answer. Both roles run on the reviewer's family and effort unless the calling skill names a separate family and effort for the breaker.

Pin the base: the one the caller passes, otherwise `git merge-base HEAD <remote>/<default-branch>`, where the remote is the one the change merges into (`upstream` on a fork), or `HEAD` when the change is uncommitted only. Reuse any passing check a delegate already ran on the same revision, uncommitted changes, and build; run only the checks that cover the change and haven't passed on this tree yet, through the repo's verify skill when it has one (`.agents/skills/verify/`), and fix any that fail before round 1. Record the revision they ran on, uncommitted changes included.

Start every round as a fresh `delegate_task`. Pushback and later rounds go in the new brief, never in a follow-up message to a finished reviewer. A timeout or error is not approval: restart the agent that failed, once.

Loop once per change, after its last part is built, on the whole diff: a part still being built, such as one phase or one builder's share, gets its checks, never a loop of its own. A part that ships on its own, such as its own PR, is a change. When the diff changes only comments, docs or formatting, run no loop and say so in the final message. In round 1, start the reviewer and the breaker in parallel, the breaker with `isolation: "worktree"`. Skip the breaker when the diff changes no code that runs. When worktrees don't isolate the runtime (such as a shared editor or live place), still start a breaker scoped to what can be tested in isolation (pure modules, exported scripts, harnesses) and mark live-only conditions `COULDN'T TEST`. In a light run (the tier `see-it-through` passes), start no breaker in round 1; once the reviewer replies, start one scoped to the conditions on its Not verified line that a test could settle, if any.

Write the filled-in header below once to `<scratchpad>/loop-header.md` (linking to `<scratchpad>/checks.md` or file paths for long fields instead of pasting them inline), and pass its path with the verbatim reviewer or breaker brief below (substituting the diff or scratch-copy command only when the changed code isn't in git, and applying §3's changes in later rounds); never summarize, compress, or drop the `Conditions`-before-diff, `[structure]`, or `[standards]` lines. Have each reviewer also save its full reply to `<scratchpad>/r1-review.md` (and `r2-review.md` if round 2 runs) so fixers, dispute rounds, and round 2 read it by path instead of the lead re-typing conditions or findings. The header file holds:

```
Repo: <abs path>  Base: <sha>  Out of scope: <scope>
Standards: <the repo's rule files, such as AGENTS.md or CONTRIBUTING.md; or none>
Setup: <what every shell must run first, such as a pinned-toolchain script, and what a fresh checkout needs, such as an install; or none>
Checks: <each check run: its command, verdict, the revision or build it ran on, uncommitted changes included, and where its evidence is; or none>  Running now: <checks still in progress; or none>
Request: <the user's request or brief, word for word, or its absolute path>
Approach: <the approved approach, or its absolute path; or none>. Its claims are the author's: check the ones the diff relies on.
Acceptance: <the commit or patch holding the acceptance checks written before the change; or none>
Diff: git diff <base>; also read untracked files from git status --short.
Conditions: before reading the diff, write acceptance conditions from the Request: what the user should see or get back on success, failure, cancellation and retry; after a partial failure (what is left in memory, on disk and on screen); on a repeat, or an earlier attempt finishing after a newer one; when an await returns after the user moved on; on every surface that shows the outcome, cached data included; and a way out of every state the change can leave. Write one only where the changed code reaches that case: on the intended path, through every other caller of the changed code, and through every other writer of state the change now trusts (search for both).
```

Reviewer brief, after the header:

```
Review only: read and trace. Do not edit, commit, push, comment, start subagents, or write or run tests or builds.
Write the acceptance conditions as Conditions says, then how you would make the change within the Approach. Start your final reply with both, word for word; the VERDICT line follows them.
Find problems with the change, tracing each condition through the code to what the user sees or gets back. Your approach is a finding only where it meets a condition the diff fails, or meets every condition with less code.
For each bug you find, name its class and look for the same mistake in the rest of the diff and its callers, including a sibling case the change handles differently; report one finding per class, listing every location.
Check the change against the Standards files; tag those findings [standards], and skip what linters and type checks enforce.
Flag as nits code or guards no condition needs, new code the repo or platform already provides, and code that departs from the Standards or the surrounding code's conventions; not style you merely prefer.
Check whether the change introduces competing ownership of state, a decision made in two places, an obligation callers must remember, or a boundary callers can bypass; tag those [structure], naming the code and its consequence, and grade them by the definitions below. A different design with no such consequence is a nit; a larger redesign is a finding only with why the smallest correction can't fix it.
An edit to a check in Acceptance that stops it proving what it promised is a should.
blocker = the intended case is wrong. should = a problem this change causes that a supported action or input can reach: a user action, files on disk, an I/O failure, files the user made, shown by running it or traced through the code, including through callers the diff didn't touch. A test the change adds that can pass without the behaviour it proves is a should.
nit = style, small perf, polish. pre-existing = the same failure happens on the base, shown by a test or a trace, and the change neither makes it easier to reach nor contradicts a claim it makes.
VERDICT: APPROVE or CHANGES, then one line per finding:
S1 [blocker|should|nit|pre-existing] <file>:<line> <claim>. Fix: <smallest fix>
then Checked: one line per condition: <file>:<line> and what that line establishes.
then Not verified: what you could not confirm, and why; or none.
```

Breaker brief, after the header:

```
Break this change. Do not commit, push, comment, or start subagents.
Work only in your own checkout, the working directory you started in, which is a copy of <repo>'s HEAD. First bring over the uncommitted part of the change: git -C <repo> diff HEAD | git apply, then copy the untracked files listed by git -C <repo> status --short. Never change files in <repo> or the user's config, and run nothing that pushes, posts, or notifies; package-manager caches are fine. Skip E2E runs and anything listed in Running now; compile only what your tests need. Don't rerun a check Checks lists as passing on the tree, uncommitted changes and build your checkout has; the guards you undo and the tests you write still run.
Write the acceptance conditions as Conditions says. For each, write and run the smallest test that would fail if the condition broke, asserting on what the user sees or gets back.
For each test below E2E that the change adds as proof, undo the guard it should catch, or break its precondition, run it, then restore the code.
COULDN'T TEST is only for a condition this level can't reach, such as one that needs E2E. A slow queue or your own broken setup is not one: batch your tests into one job, wait for it without cancelling, and fix your setup.
Before you reply, write a patch of your passing tests that cover a condition no existing test covers to <keep path>, stop any process you started, and release anything shared you reserved; leave the rest of your checkout as it is.
Reply, one line per condition: B1 HELD <condition> — <command>; B2 BROKE <condition> — <command> and the failing output; or B3 COULDN'T TEST <condition> — why. Then one line per proof test: P1 FAILS <test> with <guard> undone; or P2 STILL PASSES <test> with <guard> undone. Then: Kept: <keep path> and the condition each test covers; or none.
```

Pick `<keep path>`: an absolute path outside both checkouts.

## 2. Answer findings

Grade each finding yourself by the reviewer brief's definitions, whatever label it came with. Treat each BROKE and STILL PASSES line as a finding.

- Agree: reproduce it first, with a test that fails on the current code when a meaningful one is practical, otherwise a direct reproduction (command and output) with its limits noted; check a claim about facts, such as what CI runs or what the base does, against its source. Then search the changed code's sibling cases and callers for more of the finding's class, and apply the smallest fix to every instance the change introduced or exposed; list unrelated pre-existing ones as follow-ups. Show the test passes (for a STILL PASSES finding, that the fixed test fails with the guard undone), and keep the test. Prefer deleting or narrowing code over a new lock, cache, helper, or option.
- Disagree: say why, with evidence (a test or command output). A reason read from the code alone, such as "that can't happen", leaves the finding disputed, not dropped or graded down.
- Nit: on code the diff adds, changes or moves, apply it when its fix deletes code, reuses what the repo or platform provides, or brings code in line with the Standards or the surrounding code, keeping every check passing and without trading clarity for length. Decline in one line a nit that adds a path, case, option or compatibility layer, one whose fix changes what the user sees or gets back, and one that is only taste.
- Pre-existing or out of scope: decline in one line.

Commit each test in the breaker's patch that the `make-verifiable` skill's [tests.md](../make-verifiable/tests.md) would ship, or name the existing test that covers its condition; keep the rest as evidence and say why.

Never agree just to end the loop. Re-run the checks the fixes touch and `git diff --shortstat <base>`; remove what the review added outside tests that no accepted finding needs, keeping the smallest correct fix even when it grows the code.

## 3. Disputes and follow-up round

Settle any disputed blocker or should right away with [dispute-round.md](dispute-round.md), never with another review round. Finish the dispute round and apply any REPRODUCED fixes before deciding whether to start round 2 — never run them in parallel.

Start at most one follow-up round (round 2), and only when a round 1 fix (including one from a dispute round) did at least one of these:
- edited product code in a file outside the original diff (test files do not count);
- changed state ownership or async/concurrent ordering (such as moving a read or write across an await, or changing a lock, queue, or lifecycle transition);
- replaced the approach or public contract (swapped the algorithm, data flow, or API shape instead of patching inside it).

Do not start round 2 for guards, null or bounds checks, error handling, logic fixes inside functions already in the diff, applying the reviewer's `Fix:` (even with small adjustments), or test, type, comment, or nit edits.

When round 2 runs, pass the path to `<scratchpad>/loop-header.md` (with `Checks:` / `checks.md` updated) and `<scratchpad>/r1-review.md` (for round 1's conditions and findings), the reviewer brief without its conditions-and-sketch line, a 1-line disposition per earlier id (`S1 fixed`, `S4 refuted`, `S9 declined — reason`), and the diff path for only the hunks changed since round 1. Tell the reviewer to review only those hunks, write new conditions for the behaviour they change and their callers, number new findings after the last id, and save its reply to `<scratchpad>/r2-review.md`. When the trigger was state ownership, async/concurrent ordering, or a replaced approach, also start a breaker with `loop-header.md` and that diff path, told to write and test conditions only for those hunks and their callers. Answer round 2's findings as §2 says, settle any disputed blocker or should with [dispute-round.md](dispute-round.md), and stop: never start round 3.

## 4. Finish

Done when every accepted finding is fixed and proven by its test, every disputed blocker or should has been through [dispute-round.md](dispute-round.md), every started reviewer and breaker has finished with a verdict (an error or timeout restarted once, never treated as passing; a second failure reported as unverified), and any required round 2 is complete. Send a fresh breaker on any COULDN'T TEST whose cause can be fixed; list one that needs E2E for the author. A finding [dispute-round.md](dispute-round.md) leaves INCONCLUSIVE ends the loop finished with unresolved disputes, not approved. Declined nits and pre-existing findings stay declined.

Final message: rounds run, the models, what the findings changed, each tagged behaviour, test, claim, or polish, diff size before and after, any finding dropped because a test or output showed it wrong, and each declined nit or pre-existing finding with its reason. Add what the breaker tested, what broke, which of those the reviewer also found, and each condition no committed test covers. If a dispute round ran, give each outcome. List each unconfirmed risk in plain words. If `evals/results.jsonl` exists and the reviewer model differs from the last one in it, say so and offer a run of the regression suite ([evals/README.md](evals/README.md)).
