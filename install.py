"""Install the bundled skill and merge the user's global delegation preference."""

import os
import stat
import tempfile
from codecs import BOM_UTF8
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL = Path("skills/subagent-steward")
FILES = (
    "SKILL.md",
    "agents/openai.yaml",
    "references/model-guidance.md",
    "references/primary-model.md",
    "scripts/read_primary_model.py",
    "scripts/read_primary_model.ps1",
    "scripts/read_primary_model.sh",
)
START = b"<!-- subagent-steward:start -->"
END = b"<!-- subagent-steward:end -->"


def block_span(data):
    if START not in data and END not in data:
        return None
    start = data.find(START)
    end = data.find(END)
    lines = data.removeprefix(BOM_UTF8).splitlines()
    if (
        data.count(START) != 1
        or data.count(END) != 1
        or end <= start
        or START not in lines
        or END not in lines
    ):
        raise ValueError(
            "Check missing, repeated or misplaced Subagent Steward markers."
        )
    return start, end + len(END)


def merge_agents(original, snippet):
    """Keep bytes outside the managed block, including any BOM and final newline."""
    original.decode("utf-8-sig")
    if b"\0" in original:
        raise ValueError("AGENTS.md must be UTF-8.")
    block = snippet.decode("utf-8-sig").strip().encode().replace(b"\r\n", b"\n")
    if block_span(block) != (0, len(block)):
        raise ValueError("Invalid AGENTS snippet.")
    span = block_span(original)
    newline = b"\r\n" if b"\r\n" in original else b"\n"
    block = block.replace(b"\n", newline)
    if span:
        start, end = span
        return original[:start] + block + original[end:]
    prefix = original
    if prefix not in (b"", BOM_UTF8):
        prefix += newline if prefix.endswith(b"\n") else newline * 2
    return prefix + block + newline


def replace_file(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(data)
        if path.exists():
            temporary.chmod(stat.S_IMODE(path.stat().st_mode))
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def read_target(home, relative):
    path = home
    for part in relative.parts:
        path /= part
        if path.is_symlink() or not path.resolve().is_relative_to(home):
            raise ValueError(f"Check linked installation path before updating {path}")
    return path.read_bytes() if path.exists() else None


def install(home):
    home = home.expanduser().resolve()
    source = ROOT / SKILL if (ROOT / SKILL).is_dir() else ROOT / SKILL.name
    files = {SKILL / name: (source / name).read_bytes() for name in FILES}
    agents = Path("AGENTS.md")
    before = {path: read_target(home, path) for path in [*files, agents]}
    snippet = (ROOT / "examples/AGENTS.snippet.md").read_bytes()
    files[agents] = merge_agents(before[agents] or b"", snippet)
    changes = [path for path in files if files[path] != before[path]]
    if not changes:
        print(f"Already configured at {home}")
        return

    existing = [path for path in changes if before[path] is not None]
    if existing:
        backup = Path(tempfile.mkdtemp(prefix="subagent-steward-backup-", dir=home))
        print(f"Backup at {backup}")
        for path in existing:
            (backup / path).parent.mkdir(parents=True, exist_ok=True)
            (backup / path).write_bytes(before[path])

    written = []
    try:
        for path in changes:
            if read_target(home, path) != before[path]:
                raise RuntimeError(f"File changed during installation at {home / path}")
            replace_file(home / path, files[path])
            written.append(path)
        for path, data in files.items():
            if read_target(home, path) != data:
                raise RuntimeError(f"Verification failed at {home / path}")
    except Exception:
        for path in reversed(written):
            if read_target(home, path) == files[path]:
                if before[path] is None:
                    (home / path).unlink()
                else:
                    replace_file(home / path, before[path])
        raise
    print(f"Installed {home / SKILL} and configured {home / agents}")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--codex-home", type=Path, default=os.getenv("CODEX_HOME") or "~/.codex"
    )
    try:
        install(parser.parse_args().codex_home)
    except (OSError, ValueError, RuntimeError) as error:
        parser.error(str(error))
