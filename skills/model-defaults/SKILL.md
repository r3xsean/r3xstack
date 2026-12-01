---
name: model-defaults
description: The model and effort each role runs on when the request names none, including when one provider is out.
disable-model-invocation: true
---

Each model is the newest of its family in `orchestrator_capabilities`, at the effort given. The `see-it-through` skill sets a run's tier; a skill with no tiers uses the light and medium column.

Use the table for both providers unless the user says a provider is out or to use only one, or a call fails because a provider's usage is out. From then on, every role, the one whose call failed included, takes the table of the provider that's left; only a role-specific override from the user replaces a cell, never a provider-only label or a mention of the host thread's model. This comes before a skill's own fallback for an unavailable model, a retry on the same model included. The run's report to the user says which roles switched, and when.

**Both providers**

| Role | Light and medium | Heavy |
|---|---|---|
| The other model: debate partner | Sol at high | Astra at high |
| The runner: argues the approach | Opus at xhigh | Fable at high |
| The reviewer, the breaker and the fact-check | Sol at high | Sol at high |
| The second look | Fable at high | Fable at high |

**Claude only**

| Role | Light and medium | Heavy |
|---|---|---|
| The other model: debate partner | Fable at medium | Fable at high |
| The runner: argues the approach | Opus at xhigh | Opus at xhigh |
| The reviewer | Fable at medium | Fable at medium |
| The breaker and the fact-check | Opus at high | Opus at high |
| The second look | Fable at high | Fable at high |

**GPT only**

| Role | Light and medium | Heavy |
|---|---|---|
| The other model: debate partner | Astra at high | Astra at high |
| The runner: argues the approach | Sol at high | Sol at high |
| The reviewer, the breaker and the fact-check | Sol at high | Sol at high |
| The second look | Astra at high | Astra at high |
