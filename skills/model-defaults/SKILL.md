---
name: model-defaults
description: Use when choosing the model and effort for a workflow role or a delegated task the request names none for, including when a provider is out.
---

Each model is the newest of its family in `orchestrator_capabilities`, at the effort given, unless a cell names an exact id. The `see-it-through` skill sets a run's tier; a skill with no tiers uses the light and medium column.

Use the table for both providers unless the user names another table or says a provider is out, or a call fails because a provider's usage is out: when Claude is out (or the user asks for Gemini mode / no Claude), switch to **Gemini + GPT**; when GPT is out (or the user asks for Claude only), switch to **Claude only**; when the user asks for GPT only, or Gemini also runs out under **Gemini + GPT**, switch to **GPT only**. From then on, every role, the one whose call failed included, takes the new table; only a role-specific override from the user replaces a cell, never a provider-only label or a mention of the host thread's model. This comes before a skill's own fallback for an unavailable model, a retry on the same model included. The run's report to the user says which roles switched, and when. Outside **Gemini + GPT**, Gemini running out switches no role: its roles are skipped.

**Both providers**

| Role | Light and medium | Heavy |
|---|---|---|
| Lead (launched threads) and product builder (shipping code) | Opus at medium | Opus at high |
| Non-shipping work (research, audits, repro, experiments, tooling/harnesses, post-build) | Sol at medium | Sol at high |
| The other model: debate partner | Sol at high | Astra at high |
| The runner: argues the approach | Opus at high | Opus at high |
| The reviewer and the breaker | Sol at high | Sol at high |
| Fact-check, `kaizen` reviewers, and merges | Sol at medium | Sol at medium |
| The second look (`incorporate`: Fable at medium) | None | Fable at high |

**Claude only**

| Role | Light and medium | Heavy |
|---|---|---|
| Lead (launched threads) and product builder (shipping code) | Opus at medium | Opus at high |
| Non-shipping work (research, audits, repro, experiments, tooling/harnesses, post-build) | Opus at medium | Opus at high |
| The other model: debate partner | Fable at medium | Fable at high |
| The runner: argues the approach | Opus at high | Opus at high |
| The reviewer | Fable at medium | Fable at medium |
| The breaker | Opus at high | Opus at high |
| Fact-check, `kaizen` reviewers, and merges | Opus at medium | Opus at medium |
| The second look (`incorporate`: Fable at medium) | None | Fable at high |

**GPT only**

| Role | Light and medium | Heavy |
|---|---|---|
| Lead (launched threads) and product builder (shipping code) | Sol at medium | Sol at high |
| Non-shipping work (research, audits, repro, experiments, tooling/harnesses, post-build) | Sol at medium | Sol at high |
| The other model: debate partner | Sol at high | Astra at high |
| The runner: argues the approach | Sol at high | Sol at high |
| The reviewer and the breaker | Sol at high | Sol at high |
| Fact-check, `kaizen` reviewers, and merges | Sol at medium | Sol at medium |
| The second look (`incorporate`: Astra at high) | None | Astra at high |

**Gemini + GPT**

Use only `gemini-4-neon` on provider `antigravity` (with `thought_level`) for Neon cells; never other Gemini models.

| Role | Light and medium | Heavy |
|---|---|---|
| Lead (launched threads) and product builder (shipping code) | Neon at medium | Neon at high |
| Non-shipping work (research, audits, repro, experiments, tooling/harnesses, post-build) | Sol at medium | Sol at high |
| The other model: debate partner | Sol at high | Astra at high |
| The runner: argues the approach | Neon at high | Neon at high |
| The reviewer and the breaker | Sol at high | Sol at high |
| Fact-check, `kaizen` reviewers, and merges | Sol at medium | Sol at medium |
| The second look (`incorporate`: Astra at high) | None | Astra at high |

**Gemini roles**, on top of whichever table above is in use

| Role | Model |
|---|---|
| The rewriter (`plain-words`) | `gemini-4-neon` on provider `antigravity`, `thought_level` medium |
