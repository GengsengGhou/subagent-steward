# 安装和升级 / Installation

[English](#english)

用户明确请求完整安装或配置时，安装技能并合并全局分工偏好。仅请求安装技能时，只复制技能目录。阅读仓库链接无需改动本机。

## 完整安装

1. 从[最新正式发布页](https://github.com/GengsengGhou/subagent-steward/releases/latest)下载并解压 `subagent-steward-v*.zip`。若用户指定了版本，使用相应标签。技能和配置片段应来自同一版本。
2. 查看[将要添加的偏好](examples/AGENTS.snippet.md)。它要求 Codex 在较大的任务中使用技能，并在客户端允许的范围内按子任务选择模型和推理强度。全局偏好适用于各项目。
3. 在解压目录中用 Python 3.9+ 运行 `python install.py`，或使用下方手动步骤。升级时执行相同操作。默认安装到 `$CODEX_HOME`，未设置时使用 `~/.codex`。可用 `--codex-home <目录>` 指定其他位置。
4. 核对安装目录中的 `skills/subagent-steward/SKILL.md` 和全局 `AGENTS.md`。后者应恰有一个与发行包一致的标记块，其他偏好保持原样。向用户说明安装版本、位置和备份路径。下一轮可以使用 `$subagent-steward`，建议新开对话检查全局偏好。

安装器只使用 Python 标准库。它先把需要替换的旧文件备份到安装目录下的 `subagent-steward-backup-*`，再写入并核对文件。相同内容无需重写。遇到标记缺失一端、重复或顺序异常时，先检查旧配置再重试。安装器不修改项目配置、主模型或 `config.toml`。

## 手动安装或仅安装技能

1. 备份待替换的文件。将发行包中的 `subagent-steward/` 复制到 `$CODEX_HOME/skills/`，保留个人文件。使用源码时，技能目录为 `skills/subagent-steward/`。仅安装技能到此结束，使用 `$skill-installer` 也只完成这一步。
2. 完整安装还需把 [AGENTS.snippet.md](examples/AGENTS.snippet.md) 的内容合并到 `$CODEX_HOME/AGENTS.md`。文件不存在就新建。已有 `<!-- subagent-steward:start -->` 到 `<!-- subagent-steward:end -->` 的完整区块时仅替换该区块，否则在末尾追加一次。标记有歧义时请先核对，避免覆盖其他偏好。按上文第 4 步核验。

## English

Full setup installs the skill and merges a global preference into `AGENTS.md` across projects. Only perform full setup when the user requests it. A link by itself is for reading. Respect skill-only requests.

1. Extract `subagent-steward-v*.zip` from the [latest stable release](https://github.com/GengsengGhou/subagent-steward/releases/latest) or the requested tag. Use the same release for the skill and [preference](examples/AGENTS.snippet.md).
2. Review the preference and run `python install.py` from the extracted directory with Python 3.9+ for both installs and upgrades. It uses the standard library and targets `$CODEX_HOME` (default `~/.codex`) or `--codex-home <directory>`. Existing files that will change are backed up under `subagent-steward-backup-*` there. Unchanged files, project settings, and `config.toml` are left alone.
3. For manual setup, back up affected files and copy the bundled `subagent-steward/` folder into `$CODEX_HOME/skills/`, preserving personal files. The source tree uses `skills/subagent-steward/`. Stop here for skill-only installs, including those using `$skill-installer`. For full setup, merge the snippet into `$CODEX_HOME/AGENTS.md`, creating it if needed. Replace only the block between the two Subagent Steward markers or append once if both are absent. Resolve ambiguous markers before proceeding.
4. Verify the installed `skills/subagent-steward/SKILL.md` and, for full setup, exactly one matching block in the global file with unrelated instructions intact. Report the version, location, and any backup path. Invoke `$subagent-steward` on the next turn. Open a new conversation to check global preferences.
