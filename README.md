# 子智能体管家 / Subagent Steward

[English](#english) · [完整安装](INSTALL.md) · [v4.0.1 发布说明](https://github.com/GengsengGhou/subagent-steward/releases/tag/v4.0.1) · [下载安装包](https://github.com/GengsengGhou/subagent-steward/releases/download/v4.0.1/subagent-steward-v4.0.1.zip)

子智能体管家是一款社区维护的 Codex 技能。它帮助主智能体决定哪些工作适合自己完成，哪些可以交给子智能体，以及怎样选择模型和推理强度。你在对话中选择的主模型和推理强度由你控制。

把这句话发给 Codex 即可请求[完整安装或升级](INSTALL.md)。

```text
请帮我完整安装并配置 https://github.com/GengsengGhou/subagent-steward 的最新正式版，包括技能和全局 AGENTS.md，保留我的其他设置。
```

## 怎么分工

需要连续判断、反复使用同一份上下文时，主智能体可以自己做完整个任务。能独立完成的调查、实现或复核可以并行进行。交接时也会考虑说明背景、返工和整合的成本。

例如，迁移科学计算代码时，主智能体可以继续追查数值偏差，同时安排子智能体对照参考输出、检查独立模块或整理使用说明。子智能体自行决定如何实现和验证，主智能体负责关键判断、检查实际成果和最终交付。

| 主模型族 | 可委派的模型族 |
| --- | --- |
| Astra | Astra、Sol、Terra、Luna |
| Sol | Sol、Terra、Luna |
| Terra | Terra、Luna |
| Luna | Luna |

这些边界适用于整次委派，包括后续拆分、角色配置和型号回退。用户明确授权时可以扩大范围。子智能体只有在父智能体明确授权的范围内才能继续委派。技能不设固定人数或用量配额，实际并发取决于客户端。

## 怎么选模型

按任务的整体需求选择模型族，综合考虑质量、时间、工具适配性和总成本。各模型族的优势有重叠，以下是选用时的参考。

| 模型族 | 常见适用场景 |
| --- | --- |
| Astra | 复杂工程、科学研究、视觉设计、跨领域推理 |
| Sol | 编程、工程实现、专业工作、多步骤调查和综合交付 |
| Terra | 高效的视觉理解、电脑操作、写作和局部代码修复 |
| Luna | 经济高效的聚焦执行、明确约束下的问题求解和大量重复工作 |

例如，同样输入一张截图，提取图表数值时可以选 Terra，排查截图中报错的代码路径时可以选 Sol，重新设计整个界面时可以选 Astra。

每次委派都按子任务独立选择模型和推理强度，并显式传入客户端允许指定的参数。如果只能调强度，仍然单独选强度。父子任务需求相同，或客户端要求继承时，两者的配置可能相同。

- **版本选择**　默认在选定模型族内使用当前客户端支持的最新兼容版本。版本号按数字分段比较，型号不可用时从新到旧回退。用户明确指定的型号优先，替换须有相应授权。
- **客户端兼容**　优先复用当前可用信息。必要时使用原生型号列表，缺少列表时参考派发工具的可选项或已知继承行为。整个模型族不可用时，改选范围内合适的模型族。无法安全确定可用人选或缺少派发工具时，主智能体直接完成。
- **主模型识别**　优先使用本轮明确的主模型信息。信息缺失时，主智能体可以调用随附的只读脚本，使用已有的 Python 3.9+ 环境或 PowerShell、POSIX sh 启动器。脚本只核对当前会话的本地元数据。无法识别时按 Sol 的委派范围处理。

新型号沿用已知模型族的命名方式，且客户端允许选择时，通常无需更新技能。具体型号、强度和继承方式由客户端决定。技能提供分工指引，实际用量取决于任务和计费方式。

## 安装

- **完整安装或升级**　从[最新正式发布页](https://github.com/GengsengGhou/subagent-steward/releases/latest)下载发行包，解压后在该目录运行 `python install.py`（Python 3.9+）。它会安装技能并把[分工偏好](examples/AGENTS.snippet.md)合并到全局 `AGENTS.md`。有改动的旧文件会先备份。没有 Python 时可按[安装说明](INSTALL.md)手动完成。
- **仅安装技能**　将发行包内的 `subagent-steward/` 放入 `$CODEX_HOME/skills/`（默认 `~/.codex/skills/`），或让 `$skill-installer` 从正式标签安装 `skills/subagent-steward`。这种方式不会写入全局偏好。

下一轮可直接使用 `$subagent-steward`。建议新开对话验证全局偏好。

[技能正文](skills/subagent-steward/SKILL.md) · [模型选择依据与兼容细节](skills/subagent-steward/references/model-guidance.md) · [主模型读取说明](skills/subagent-steward/references/primary-model.md)

## English

Subagent Steward is a community-maintained Codex skill. It keeps your primary model and reasoning effort under your control. The lead can handle a tightly coupled task directly or delegate independent work in parallel. Workers own their results and checks. The lead reviews the evidence and delivers the outcome.

Ask Codex for a [full installation or upgrade](INSTALL.md#english).

```text
Install and configure the latest stable release of https://github.com/GengsengGhou/subagent-steward including the skill and global AGENTS.md. Preserve my other settings.
```

| Primary family | Allowed worker families |
| --- | --- |
| Astra | Astra, Sol, Terra, Luna |
| Sol | Sol, Terra, Luna |
| Terra | Terra, Luna |
| Luna | Luna |

The original root's limits apply across descendants, role overrides, and fallbacks. Only explicit user authorization can widen them. Workers may subdivide within an explicit grant from their parent. The client determines capacity.

Choose for the whole task, weighing quality, time, tool fit, and total cost. The families' strengths overlap. Astra fits complex engineering, scientific research, visual design, and cross-disciplinary reasoning. Sol handles coding, implementation, professional work, and multistep investigations. Terra is efficient at visual interpretation, computer use, writing, and localized fixes. Luna is cost-effective for focused work, constrained problems, and repetitive tasks at scale.

Within a family, prefer the newest compatible version the client supports and fall back in descending numeric order. Respect explicit model choices. Select each worker's model and effort independently and pass the settings the client permits. If only effort is adjustable, still choose it for the task. Parent and worker settings can match by choice or because the client requires inheritance. Select another permitted family when appropriate or work directly if the client offers no suitable worker.

The lead uses current-turn primary metadata. When needed, the optional [local reader](skills/subagent-steward/references/primary-model.md) uses an existing Python 3.9+ interpreter with PowerShell or POSIX sh launchers available. If identity is unavailable, Sol's delegation limits apply.

For full setup, extract the ZIP from the [latest release](https://github.com/GengsengGhou/subagent-steward/releases/latest) and run `python install.py` with Python 3.9+. It backs up changed files, installs the skill and merges the [preference](examples/AGENTS.snippet.md) into your global `AGENTS.md`. See the [manual steps](INSTALL.md#english) if Python is unavailable. For the skill alone, ask `$skill-installer` to install `skills/subagent-steward` at the same tag. Invoke `$subagent-steward` on your next turn. Start a fresh conversation to check global preferences.

[Skill](skills/subagent-steward/SKILL.md) · [Model guidance](skills/subagent-steward/references/model-guidance.md) · [MIT License](LICENSE)
