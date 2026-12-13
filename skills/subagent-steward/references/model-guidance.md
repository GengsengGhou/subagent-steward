# Worker selection

Use the capabilities of the native dispatch tool in the current session. The root model tells you which families are allowed. The worker catalog tells you which models can run.

## When options are unclear

- Use a current native catalog or the dispatch tool's own supported choices. If discovery is absent or fails, the tool's declared options and known inheritance rules still apply. Never construct an ID or treat a documentation example as an exhaustive list.
- Choose the newest compatible model in the selected family using the client's current designation or numeric version components. Ignore provider prefixes and snapshot dates when comparing model generations. Pass the exact advertised ID. Respect a pinned user choice and surface any conflict.
- If the model is unavailable, consider older compatible versions of that family in descending order. A rejected effort calls for a supported effort on the same model. A failed task, capacity limit, or network error alone says nothing about model availability.
- Respect role overrides and inheritance. Where `collaboration.spawn_agent` requires it, use `fork_turns: "none"` and a self-contained assignment for explicit model or effort settings. Omit unsupported fields. If no known worker fits the original limits, finish directly.

## Basis

The family boundaries, preference for the newest compatible version, and bounded nesting rule are project choices.

- [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) covers inheritance, parallel work, and coordination costs.
- [Model selection](https://developers.openai.com/api/docs/guides/model-selection) gives overlapping examples across quality, latency, and cost priorities.
- [Codex pricing](https://learn.chatgpt.com/docs/pricing) distinguishes plan allowances, credits, and API billing. Token share alone cannot establish savings.
- [Long-running work](https://learn.chatgpt.com/codex/long-running-work) explains the potential usage cost of Persistent mode.
