import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import install


class InstallationTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="steward-test-")
        self.addCleanup(temporary.cleanup)
        self.home = Path(temporary.name) / "codex"
        self.agents = self.home / "AGENTS.md"
        self.skill = self.home / install.SKILL
        self.snippet = (install.ROOT / "examples/AGENTS.snippet.md").read_bytes()

    def test_fresh_home_and_repeat(self):
        install.install(self.home)
        source = install.ROOT / install.SKILL
        expected = {
            p.relative_to(source): p.read_bytes()
            for p in source.rglob("*")
            if p.is_file() and "__pycache__" not in p.parts
        }
        self.assertEqual({Path(name) for name in install.FILES}, set(expected))
        for name, data in expected.items():
            self.assertEqual((self.skill / name).read_bytes(), data)
        self.assertEqual(self.agents.read_bytes(), self.snippet)
        with patch.object(install, "replace_file") as replace:
            install.install(self.home)
            replace.assert_not_called()
        self.assertFalse(list(self.home.glob("*backup*")))

    def test_upgrade_and_backup(self):
        self.skill.mkdir(parents=True)
        old = self.skill / "SKILL.md"
        old.write_bytes(b"my old skill")
        notes = self.skill / "personal.md"
        notes.write_bytes(b"keep")
        prefix = install.BOM_UTF8 + "日常偏好\r\n".encode()
        suffix = b"\r\n## Other preferences"
        original = prefix + install.START + b"\r\nold\r\n" + install.END + suffix
        self.agents.write_bytes(original)
        install.install(self.home)
        block = self.snippet.rstrip().replace(b"\n", b"\r\n")
        self.assertEqual(self.agents.read_bytes(), prefix + block + suffix)
        self.assertEqual(notes.read_bytes(), b"keep")
        (backup,) = self.home.glob("*backup*")
        self.assertEqual((backup / "AGENTS.md").read_bytes(), original)
        self.assertEqual(
            (backup / install.SKILL / "SKILL.md").read_bytes(), b"my old skill"
        )
        install.install(self.home)
        self.assertEqual(list(self.home.glob("*backup*")), [backup])

    def test_cli_home_and_append(self):
        self.home.mkdir()
        self.agents.write_bytes(b"my own settings")
        subprocess.run(
            [sys.executable, str(install.ROOT / "install.py")],
            env=dict(os.environ, CODEX_HOME=str(self.home)),
            check=True,
        )
        self.assertEqual(
            self.agents.read_bytes(), b"my own settings\n\n" + self.snippet
        )

    def test_ambiguous_markers_or_encoding_stop_before_install(self):
        self.home.mkdir()
        for data in (
            install.START,
            install.END,
            self.snippet * 2,
            install.END + b"\n" + install.START,
            b"inline " + self.snippet,
            "my settings".encode("utf-16"),
        ):
            with self.subTest(data=data):
                self.agents.write_bytes(data)
                with self.assertRaises(ValueError):
                    install.install(self.home)
                self.assertEqual(self.agents.read_bytes(), data)
                self.assertFalse(self.skill.exists())

    def test_failed_write_restores_existing_files(self):
        self.skill.mkdir(parents=True)
        old = self.skill / "SKILL.md"
        old.write_bytes(b"prior")
        replace_file = install.replace_file

        def fail_on_agents(path, data):
            if path == self.agents:
                raise OSError("simulated write failure")
            replace_file(path, data)

        simulated_failure = self.assertRaisesRegex(OSError, "simulated write failure")
        with patch.object(install, "replace_file", fail_on_agents), simulated_failure:
            install.install(self.home)
        self.assertEqual(old.read_bytes(), b"prior")
        self.assertEqual([p for p in self.skill.rglob("*") if p.is_file()], [old])
        self.assertFalse(self.agents.exists())
