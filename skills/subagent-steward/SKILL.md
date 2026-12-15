---
name: subagent-steward
description: "Guide delegation, parallel work, and model choice for substantial implementation, debugging, research, or review. Skip tiny edits and routine conversation."
---

# 子智能体管家 · Subagent Steward

**If you're a worker**, choose how to complete and verify your assignment. Coordinate with peers as needed. Inherit the root's limits and skip the primary lookup. Subdivide only with explicit, bounded permission from your parent. Keep your parent informed and own integration. Permission to delegate does not automatically pass to your workers.

## Decide how to work

Respect the user's chosen primary model, effort, priorities, and authorization. Keep tightly coupled work together when shared context or continuous judgment helps. If native delegation is unavailable, work directly.

Delegate independent work in parallel when it saves time, isolates bulky context, or provides useful review. A single handoff can also help with tool fit or total cost. Include briefing, retries, and integration in that judgment.

## Choose workers

Use the root's explicit current-turn model. If missing when first needed, run the [reader](scripts/read_primary_model.py) once this turn with Python 3.9+ or follow the [launcher instructions](references/primary-model.md). If unresolved, use Sol's limits without claiming the primary is Sol.

| Root family | Allowed worker families |
| --- | --- |
| Astra | Astra, Sol, Terra, Luna |
| Sol | Sol, Terra, Luna |
| Terra | Terra, Luna |
| Luna | Luna |

These limits follow all descendants, roles, and fallbacks. Only explicit user authorization can widen them.

Choose for the whole task, weighing quality, time, tool fit, and total cost. Any suitable worker can own a complete outcome. These strengths overlap.

- **Astra** excels at complex engineering, scientific research, visual design, and reasoning across disciplines.
- **Sol** handles coding, engineering implementation, professional work, and multistep investigations and delivery.
- **Terra** is efficient at interpreting visual information, using apps, writing, and fixing localized bugs.
- **Luna** is cost-effective for focused execution, problem solving under clear constraints, and high-volume or repetitive work.

## Use what the client supports

Choose each worker's model and reasoning effort independently for its task. Pass each setting explicitly when the native tool permits. With `collaboration.spawn_agent`, use `fork_turns: "none"` and a self-contained assignment for overrides. If only effort is selectable, still choose it. Inherit settings when they fit or the client requires it, within the root's limits.

Use current worker options or consult `list_agent_models` once this turn when needed and available. If discovery fails, rely on the dispatch tool's options and known inheritance behavior.

If the user requires a specific model, report unavailability and substitute only as authorized. Otherwise, prefer the newest compatible version in the chosen family. Compare version components numerically and fall back from newest to oldest within that family. Never invent IDs. If the effective family is unavailable, unknown, or outside the root's limits, choose another suitable permitted family or work directly.

Choose supported effort for the subtask. Luna often benefits from `high`. Use lighter effort for quick work or choose `xhigh` or `max` directly when depth helps. Avoid automatically inheriting `persistent`. See [model guidance](references/model-guidance.md) for uncertain availability or overrides.

## Hand off and accept

Give each worker the outcome, context, constraints, root limits, and how to check success. Separate concurrent edits and identify who integrates. Reuse suitable workers. Avoid duplicate work and busy polling.

The lead retains key decisions and final delivery. Inspect actual results and relevant evidence. Resolve gaps with the original worker, another perspective, or direct work. Report material limitations and model substitutions honestly.
