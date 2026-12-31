#!/usr/bin/env python3
"""安装脚本回归：首次安装、重复安装、同名冲突、用户主目录不变。"""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class InstallScriptsTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        base = Path(self.temp.name)
        self.repo = base / "repo"
        (self.repo / "scripts").mkdir(parents=True)
        (self.repo / "tools").mkdir()
        shutil.copytree(ROOT / "skills", self.repo / "skills")
        for name in (
            "install-codex-skills.sh",
            "install-claude-commands.sh",
            "sync-codex-skills.py",
        ):
            shutil.copy2(ROOT / "scripts" / name, self.repo / "scripts" / name)

        self.home = base / "home"
        self.home.mkdir()
        self.env = {
            key: value
            for key, value in os.environ.items()
            if key not in ("CODEX_HOME", "CLAUDE_COMMANDS_DIR")
        }
        self.env["HOME"] = str(self.home)

    def run_installer(self, name, *args):
        return subprocess.run(
            ["bash", str(self.repo / "scripts" / name), *args],
            cwd=self.repo,
            env=self.env,
            capture_output=True,
            text=True,
        )

    def test_first_time_local_install(self):
        codex = self.run_installer("install-codex-skills.sh", "--local")
        self.assertEqual(codex.returncode, 0, codex.stderr)
        self.assertTrue(
            (self.repo / ".agents/skills/investment-research/SKILL.md").is_file()
        )

        claude = self.run_installer("install-claude-commands.sh", "--local")
        self.assertEqual(claude.returncode, 0, claude.stderr)
        self.assertTrue(
            (self.repo / ".claude/commands/investment-research.md").is_file()
        )

        self.assertFalse((self.home / ".codex").exists())
        self.assertFalse((self.home / ".claude").exists())

    def test_repeat_local_install_preserves_existing_files(self):
        first = self.run_installer("install-codex-skills.sh", "--local")
        self.assertEqual(first.returncode, 0, first.stderr)
        target = self.repo / ".agents/skills/investment-research/SKILL.md"
        target.write_text("edited locally\n", encoding="utf-8")

        second = self.run_installer("install-codex-skills.sh", "--local")
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertEqual(target.read_text(encoding="utf-8"), "edited locally\n")
        self.assertIn("Skipped investment-research", second.stderr)
        self.assertIn("--force", second.stderr)

    def test_same_name_conflict_requires_force(self):
        skill = self.repo / ".agents/skills/investment-research"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("handwritten skill\n", encoding="utf-8")
        (skill / "notes.md").write_text("keep me\n", encoding="utf-8")

        commands = self.repo / ".claude/commands"
        commands.mkdir(parents=True)
        command = commands / "investment-research.md"
        command.write_text("handwritten command\n", encoding="utf-8")

        codex = self.run_installer("install-codex-skills.sh", "--local")
        self.assertEqual(codex.returncode, 0, codex.stderr)
        self.assertEqual(
            (skill / "SKILL.md").read_text(encoding="utf-8"), "handwritten skill\n"
        )
        self.assertTrue((skill / "notes.md").is_file())

        claude = self.run_installer("install-claude-commands.sh", "--local")
        self.assertEqual(claude.returncode, 0, claude.stderr)
        self.assertEqual(command.read_text(encoding="utf-8"), "handwritten command\n")
        self.assertIn("Skipped investment-research.md", claude.stderr)

        forced_codex = self.run_installer(
            "install-codex-skills.sh", "--local", "--force"
        )
        self.assertEqual(forced_codex.returncode, 0, forced_codex.stderr)
        self.assertNotEqual(
            (skill / "SKILL.md").read_text(encoding="utf-8"), "handwritten skill\n"
        )
        self.assertFalse((skill / "notes.md").exists())

        forced_claude = self.run_installer(
            "install-claude-commands.sh", "--local", "--force"
        )
        self.assertEqual(forced_claude.returncode, 0, forced_claude.stderr)
        self.assertNotEqual(
            command.read_text(encoding="utf-8"), "handwritten command\n"
        )

    def test_local_install_does_not_create_home_directories(self):
        self.run_installer("install-codex-skills.sh", "--local")
        self.run_installer("install-claude-commands.sh", "--local")
        self.assertFalse((self.home / ".codex").exists())
        self.assertFalse((self.home / ".claude").exists())


if __name__ == "__main__":
    unittest.main()