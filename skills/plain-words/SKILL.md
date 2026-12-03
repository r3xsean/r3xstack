---
name: plain-words
description: Use when the user wants something put in plain words or says they don't follow an agent's message; when asked to write copy people will read; or before your final message to the user when you can name what makes it hard to follow.
---

Have Gemini 4 Neon rewrite text a person will read, so it reads clearly, while you keep every fact. The model is the rewriter in [model-defaults](../model-defaults/SKILL.md). When you are Neon yourself, rewrite it yourself, with no call and no label.

## When

- **Asked.** The user asks for plain words, says they don't follow a message, or asks for copy (patch notes, a README, site text). They can ask for this on any text someone will read, at any point.
- **On your own.** Before your final message for a request, when you can name the specific thing that makes it hard to follow: a tradeoff hard to weigh, a conclusion buried under rounds of discussion, terms the user hasn't met. Once per request. Never for progress updates, messages to other agents, or a `see-it-through` run under auto approve or auto ship.

## The call

Start the rewriter with `delegate_task`, not in wait mode: a rewrite can outlast a wait. Send nothing until it returns. Give it:

- the draft: your message; when the user didn't follow a message, that message; for copy, your draft or the source material;
- who will read it, and the problem you named or what the user asked;
- the background the draft assumes that its reader may lack, limited to what you have verified; when the user didn't follow a message, also what they said was unclear;
- for copy: the audience, where it will appear, and the facts it must carry;
- this instruction: "Rewrite this for its reader. Write only from what's given here: read no files, run nothing, start no agents. Keep every number, name, path, claim, decision and caveat. Reply with the rewrite, then a last line `Missing:` listing each fact you needed and didn't have, or `Missing: none`."

When it lists missing facts, supply the ones you know or can check, and call it once more. Ask the user for one only they know; until then, say in your message to them what is missing, and keep it out of the rewrite rather than guessing.

## Check and send

Compare the rewrite with the draft and its background: every number, name, path, claim, decision and caveat. When a single literal changed and both its right value and the sentence around it are unambiguous, restore it; when anything was dropped or meaning drifted any other way, send your draft. Head a sent rewrite "Rewritten by Neon: <the problem>"; for copy, tell the user it was rewritten instead of labelling the copy.

When the call fails, or Gemini's usage is out, send your draft, and make no further call on your own in this thread. A request from the user still gets one.
