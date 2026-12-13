# Resolving the root model

Only the root needs this lookup, and only when routing matters and current-turn identity is missing. Reuse the result for this turn. With an existing Python 3.9+ interpreter, run `python -B "<skill-directory>/scripts/read_primary_model.py"`.

## Launchers

When the interpreter is unknown, run the appropriate launcher. Each checks PATH for a compatible Python and the required standard library. An optional absolute path selects only that interpreter.

Windows PowerShell 5+ or pwsh

```powershell
& "<skill-directory>/scripts/read_primary_model.ps1"
& "<skill-directory>/scripts/read_primary_model.ps1" -PythonPath "<absolute-python-path>"
```

POSIX sh or Git Bash

```sh
sh "<skill-directory>/scripts/read_primary_model.sh"
sh "<skill-directory>/scripts/read_primary_model.sh" "/absolute/python/path"
```

Only a launcher's `runtime_unavailable` can justify a second launch. If the client offers bundled runtime discovery, call it once and supply its existing interpreter path. Respect execution policies. Avoid installs or configuration changes for this lookup.

## Result

For `status: "ok"`, use `routing_policy` for the root family. The reader preserves the exact `model` and `effort`. It recognizes `gpt-<numeric version>-<family>` with optional provider prefixes and dated snapshots. The native subagent tool determines which workers are available.

A metadata fallback is final for the turn. If the lookup is unavailable or fails, use Sol's delegation policy without asserting the actual model or retrying through another interpreter.

The reader looks up only `CODEX_THREAD_ID` in a read-only local state database under `CODEX_HOME` or `~/.codex`. It checks the session header and reads the latest `turn_context` within the last 1 MiB. It emits metadata only. Do not broaden a failed lookup into a history or configuration search. The storage schema is a local implementation detail and may change.
