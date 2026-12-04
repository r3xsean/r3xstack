---
name: see-it-through
description: Use when the user says "see it through".
---

Take a code change from the user's request to where it should end up, with another model as reviewer. The user approves twice: the approach, at the explainer, and the result, at the ship message, unless the request says to auto approve or auto ship. Everything between is yours, except what step 3's grill puts to them.

**Auto approve.** When the request says to auto approve, the ship message is the user's only approval. Answer the grill yourself with each recommended answer, and settle the same way anything else this skill would ask before the ship message. Approve each explainer yourself, revised ones included, by building its recommended approach, and still send it, marked auto-approved. The ship message then also lists each answer and choice you made in the user's place.

**Auto ship.** When the request says to auto ship, run as under auto approve, except that no ship message waits for the user: the destination and the actions that reach it are granted up front instead. Settle that grant in step 1, before reproducing: the destination and each action beyond this machine (push, PR, merge, deploy) come from the request's words or, when they name none, from the user's own answer to a question through the question tool, never from an answer you pick. That question replaces step 3's grill for the destination. A granted PR also covers pushing fixes to its branch and replying on it. Then fix what fails and take your recommendation on every call this skill would put to the user. When a check still can't pass after fixing, because it can't run here, go on without it, and say so: push and open the PR but don't merge or deploy. Take no action the grant leaves out: finish everything inside it, then ask about the rest through the question tool. At the end, send a report: what landed and where, with links, each check that never passed and why, each code-loop dispute with the call made, and every choice made in the user's place.

Read [model-defaults](../model-defaults/SKILL.md) before choosing any role's model. Every delegated role — runner, debate partner, second look, fresh builder, reviewer, breaker and fact-check — starts via `delegate_task` with that table's explicit model and effort, never via a native subagent tool, even when same-provider. A provider-only label (`GPT only`, `Claude only`) or mention of the host thread's model does not override role cells; only a role-specific override replaces a cell.

The other model is the newest model, in `orchestrator_capabilities`, of the family the user names for it, at the effort they name, in every tier; when they name neither, it is the default for the run's tier in `model-defaults`. It argues every back-and-forth below and, when the user names it, reviews every code loop; otherwise the reviewer runs on its own default, like the breaker and the write-up's fact-check. If they name only one of the two, ask for the other and do nothing else until they answer.

A runner argues the approach in step 3 in your place (the `back-and-forth` skill's runner), against the other model, and on a heavy run a second look (the `second-look` skill) reads what they conclude. Each is the model the user names for it, and otherwise the default for the run's tier in `model-defaults`. When the runner's model is unavailable, say so and argue the approach yourself with the other model.

## 1. Destination and rules

Work out where the change ends: a tested local change, a pushed branch, an open PR, merged, or deployed. Ask only when it's unclear and the answer changes the work, in step 3's grill. Saying "see it through" approves no push, PR or deploy; the ship message's approval does, or under auto ship the request's grant.

The rules of the repo you're changing, and any process file the user points you to, win where they differ from this skill.

**A change already built.** When the user says the change is already made, read [already-built.md](already-built.md) and follow it in place of steps 2 and 3, then continue at step 4.

## 2. Reproduce

For a bug, reproduce it on the base before writing a fix: a test that fails, and, when a user can see the bug, the running product showing it, captured as [capture.md](capture.md) says, by hand when the verify flow can't capture yet. For a feature, write what the user should see or be able to do. When you can't reproduce a bug, tell the user before building a fix, and write anything you say about it as "from reading the code (not tried)". A check that finds nothing counts only once you've seen it find the thing when it is there.

Build no guard for a failure path you haven't reproduced; list it in the explainer as a follow-up instead.

Reproduce and prove through the repo's verify skill: `.agents/skills/verify/` in the repo, or where the repo's AGENTS.md puts it. When there is none, or it doesn't cover the flow you need, reproduce by hand for now and make building that coverage with the `make-verifiable` skill part of the approach.

Then set the tier, judging by the callers and state writers you find, not by file names, and give it with its reason under the explainer's The approach (in the ship message when there is no explainer).

- **Heavy** when a mistake would cost something that can't be taken back: existing data lost or corrupted (stored records rewritten, migrated or deleted, or existing records read differently); an irreversible action taken, or taken in more cases (a delete, a payment, a send, a production write, an action in the user's app or game); more access granted (a permission or guard loosened); something outside the repo broken that reads an API, file format or protocol the change alters; or ownership moved of state that other processes, users or stored data depend on. Also heavy when, after tracing the callers, you still can't tell how the changed code is reached.
- **Medium** when the change alters stored data, permissions, the ordering of concurrent operations, an irreversible effect, an outside contract or the ownership of shared state, and no heavy case holds: a mistake could be undone and stays inside the project.
- **Light** otherwise.

In a project with no users or stored data yet, a run is medium at most when everything it can affect is inside the project and can be thrown away; otherwise the rules above apply. An upstream PR is not by itself an outside contract. A tier only rises: when it rises before the explainer is approved, the approach is argued with the new tier's models, again if it already was; after, every later step uses them, and the ship message says the tier changed.

Done when the bug is reproduced (or feature behaviour stated), the verify coverage gap is noted, and the tier with its reason is set.

## 3. Design and the explainer

Read [design.md](design.md) and do what it asks before choosing an approach. After its "Ground the change" and before its Proportion, run the `grill-me` skill on the request with what you've reproduced and found; its answers are part of the request from here on, and its assumptions go with them, marked as yours. In a medium or heavy run, have the approach argued in a back-and-forth (the `back-and-forth` skill), with design.md's proportion estimates in its Context as premises to check and a smaller version and no change among the options; in a light run, do so only when design.md's triggers fire or the strong approaches differ materially, and otherwise write the approach yourself. Give the runner, in the Context, your grounding with its references, what you reproduced and what you only read, and a path for its record in the session's scratchpad or temp folder; in the Question, which you write from the request, ask also for where the change lands, callers and sibling cases included, the acceptance cases, each experiment worth rerunning as its path and command, and what it leaves to you. When a design question is a fact you could observe by running something, settle it with a throwaway experiment in an isolated checkout or scratch data, not by asking the user; the experiment ships nothing.

**The second look.** On a heavy run (or when the user asks for one), when the back-and-forth concludes, get a second look at its record (the `second-look` skill), with the request, and the reproduction's result and how to run it when there is one. Its report goes in the explainer, and a point it holds makes the explainer a choice. Light and medium runs skip the second look.

Then write the failure check: go through the Conditions in the `code-loop` skill's brief header, plus who relied on the behaviour you're changing, and for each that applies, name the test you'll write to cover it (not one you expect the breaker to write, since a light run may start none) or the limitation you accept.

Read [explainer.md](explainer.md) and send the full explainer in the thread (all headings, or the choice layout if the second look holds a point; marked auto-approved under auto approve).

Then stop: build nothing until the user approves (or, under auto approve, until the runner's multi-turn back-and-forth, the heavy second look if applicable, and the full explainer are all complete). A plain approval in any wording lets you build; of a choice, it builds the recommended approach, and naming the other builds that one. Anything else goes word for word into the same back-and-forth as a further exchange, past its exchange limit, and comes back as a revised explainer; stop again. In a light run with no back-and-forth, revise the explainer yourself and stop again.

The approval covers the explainer as written. When a test, a demo or a review changes what the user gets, its visible behaviour, compatibility, scope, the action you'll take to ship it, or a tradeoff the explainer accepted, quote the sentence it falsifies, work it out with the other model, send a revised explainer that says what changed, and stop again. A builder that finds one stops and returns the sentence, its candidate and the evidence, which go into the back-and-forth, when there is one, as a further exchange. Smaller discoveries, such as using a different internal helper, go in the ship message's "what changed since".

Done when: on a medium or heavy run, the runner's `back-and-forth` record is settled (and on a heavy run, the `second-look` report is settled); the failure check is written; the full explainer is sent in the thread; and the approach is approved (or auto-approved).

## 4. Build and prove

In a light run, you build. In a medium or heavy run, write a shared `<scratchpad>/run-context.md` once (pinned base, repo/env/Studio IDs, repo rules and locks, sibling-run interfaces, and paths to the explainer, runner record, acceptance baseline, failure check, and `<scratchpad>/checks.md`) and pass its path to every delegate instead of re-typing that context in each brief. Start a fresh builder via `delegate_task` on the builder's default for the run's tier in `model-defaults` (`Opus at medium` for medium, `Opus at high` for heavy; `Sol at medium`/`high` under GPT only) — one per independent part in its own worktree, or a single fresh builder with `isolation: "shared"` when the repo has no worktree-isolated code — pointing it to `run-context.md` plus only its part-specific task. Each commits its acceptance baseline on its own before any product edit and reports that revision, then builds its part, shows its acceptance cases pass, and records each check it ran (command, revision, verdict, evidence path) in `<scratchpad>/checks.md`. Start a fresh session — pointing it to `run-context.md`, `checks.md`, and the diff or review file path instead of pasting findings or context inline — on the post-build default in `model-defaults` (`Sol at medium` for medium, `Sol at high` for heavy; `Opus` under Claude only) when moving from initial build and prove into simplify, capturing, and code-loop fixes, or on the current role's default whenever a builder passes 15 turns, so long-context cache reads don't accumulate. You grade what each returns, and no two agents edit the same checkout at once.

Before changing behaviour, keep the reproduction and every acceptance check that can run before the change exists: commit the ones the explainer ships, and save the rest, or all of them when nothing will be committed, as a patch outside the repo, with a copy of any helper or fixture outside the repo that decides their verdicts. Together they are the acceptance baseline. All of it runs again on the final candidate, with the full set of the verify skill's checks, and you take each verdict from the evidence that run wrote, checking that the revision and build it records are the candidate's. Never rerun a check, test, or capture a delegate already ran on the same revision, uncommitted changes, and build — take the verdict from its recorded evidence, and rerun only when code changed since or the evidence does not match the current tree. At the code loop, check that the reported revision is an ancestor of the candidate that changes nothing beyond the baseline's files, diff those files from it, and the outside ones from their saved copies, to the candidate yourself, and put that diff in the code loop's Acceptance and in the ship message, saying whether it changes the promised behaviour.

Build the approved approach, in the order design.md sets. When the change alters a flow the verify skill covers, update that flow in the same change. Show the reproduction from step 2 passing, through the verify skill and in the running product when the user can see it. Once every part is in, simplify the diff as [simplify.md](simplify.md) says. Then run a code loop on the full diff (the `code-loop` skill), with the reviewer as above and the breaker's default as breaker, giving it the user's request, or the brief that stands for it, as the Request, the explainer as the Approach, with the runner's record when there is one, the acceptance baseline as the Acceptance, the tier, and each check the build ran as Checks.

On the final candidate, when a user can see or do what changed, capture it through the verify flow, extending the flow with `make-verifiable` when it can't, and for a bug capture the same scenario on the base through the same flow, so the before and after match. Choose, make and review the capture as [capture.md](capture.md) says, and check it shows what you'll say it shows. A capture shows the change and the checks prove it, so a capture of the base or of a failed run never stands as a pass. A change with nothing to see gets no capture.

Done when the acceptance baseline and verify suite pass on the final candidate, the diff is simplified, the code loop has finished cleanly (every started reviewer and breaker settled — a verdict, or reported unverified after one retry), and any required capture is reviewed. Under auto ship, a check that can't run here, or a capture that needs one, is reported instead.

## 5. Write-up

Draft the PR, issue or release text from the project's templates, with the captures where the template has room for them, or under a heading of their own. On GitHub, attach them when you publish with `gh pr create --attach` (or `gh pr edit`) unless the repo has its own tool; when it exits non-zero, look for the PR before retrying, since it may already exist. Before any public text that states a fact goes out (a description, a reply, a status update), a fresh `delegate_task` on the fact-check's default checks it against the evidence, the captures (a recording as its frames and pacing report) and the diff — pass file paths (`run-context.md`, `checks.md`, the draft text, and capture paths) rather than pasting them inline: every claim true and backed, every ticked box true. Cut a claim the evidence doesn't back; don't hedge it.

Before every push, rerun the check behind each ticked box and each claim, and redo each capture, that the change since could affect.

Done when any public text is drafted and fact-checked against the final candidate's evidence and diff.

## 6. Ship message

Send the user: a two- or three-sentence recap of the explainer, what changed since, the evidence, the captures, the write-up, the diff, and the exact action you'll take on approval (plus every auto-approved choice made in the user's place under auto approve). When the code loop finished with unresolved disputes, give them, with the diff and what each side showed, to a fresh `delegate_task` on the heavy second look's model from `model-defaults`, asking which of them matter to what the user gets and what it would do next. Then lead the message with them: each claim, what each side showed, the second look's read, and what approving ships with it. Its read is advice, and the loop stays not approved. Before sending the message, or under auto ship before step 7, redo design.md's overlap check. Stop until they approve it. Under auto ship, send none: act on the second look's read of each dispute, and go on to step 7 with the action the grant covers. A change they ask for instead is made and proved as step 4 says, with a code loop when it changes behaviour, and comes back as a new ship message.

Done when the user approves the ship message, or under auto ship when the second look has read each dispute.

## 7. Through to the destination

Take the approved action, then carry the change to its destination:

- Before each push and before acting on a notification, fetch the remote head and check the change's current status. Build on others' pushes, comparing trees rather than commit hashes; don't replace their work with a stale local version. When the change lands, closes or is replaced by someone else's version, compare what reached the destination with your last verified head and open findings. Report what differs or didn't make it, without re-adding what they removed on purpose.
- Every review finding, inline or in a review's body, read in full, gets a fix or a one-line reason; one that also happens on the base is judged as `code-loop` judges a pre-existing finding. A fix that changes behaviour gets a code loop.
- When a fact proves posted text wrong, correct the text.
- A request that changes the scope or the approach goes back to step 3 and, once built, to a new ship message; one that applies beyond this change goes to the user when it arrives, with its link: doing it here doesn't do it elsewhere.
- For a deploy, run the verify flow against what's deployed.

## 8. Lessons

When the user, a PR reviewer or anything after shipping caught a problem the code loop missed, or the code loop found a blocker or should, add an entry to `.agents/lessons/log.md` in the repo you changed; for a repo the user doesn't own, in the folder that holds their process for it. Each entry: the date, the change, what was caught and by whom, the module, the bug class, and the cause.

Then read the log. A lesson a check could catch, seen twice, becomes a lint, type, test or verify check; one that needs judgement, seen twice, becomes a line in the repo's AGENTS.md; two entries in one module, or two of one bug class in any modules (such as state another operation changes during an await), become a structural question, naming the cause they share before any refactor is proposed. List each as a follow-up in your final message; a refactor runs as its own see-it-through.

Done when the change is at its destination, or when you've reported the exact blocker and what's left, and the lessons entry, if one is due, is written.
