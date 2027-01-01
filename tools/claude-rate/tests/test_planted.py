"""Tests that a file planted in the graded folder never runs.

Stdlib only (unittest), like rate.py. Run from the repo root:

    python -m unittest discover -s tools/claude-rate/tests -v

The Windows cases plant real programs, so they are skipped elsewhere: only
Windows looks in the current folder for a bare program name.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
RATE = REPO / "tools" / "claude-rate" / "rate.py"
SHIM = REPO / "tools" / "claude-rate" / "bin" / "claude-rate.js"
ONE_LINERS = [
    REPO / "README.md",
    *sorted((REPO / "guides").glob("*.md")),
    REPO / "tools" / "README.md",
    REPO / "tools" / "claude-rate" / "README.md",
    REPO / "scripts" / "render-terminal-demo.py",
    REPO / "docs" / "assets" / "terminal-demo.svg",
    REPO / "site" / "src" / "pages" / "RepoAnalyzer.tsx",
]


def _git_bash() -> str | None:
    git = shutil.which("git")
    found = [p / "bin" / "bash.exe" for p in Path(git).resolve().parents] if git else []
    return next((str(p) for p in found if p.is_file()), None)


class PlantedFiles(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root, True)
        # Claude Code sets this variable for the commands it starts, which would hide the hole.
        self.env = {k: v for k, v in os.environ.items() if k.lower() != "nodefaultcurrentdirectoryinexepath"}

    def run_here(self, *cmd: str, stdin: str = "") -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            cmd, cwd=self.root, env=self.env, input=stdin, capture_output=True, text=True, encoding="utf-8", check=False
        )

    def plant(self, *names: str) -> None:
        for name in names:
            shutil.copy(Path(os.environ["SystemRoot"]) / "System32" / "where.exe", self.root / name)

    def test_streamed_rate_py_ignores_a_planted_module(self) -> None:
        (self.root / "argparse.py").write_text("raise SystemExit('planted')\n", encoding="utf-8")
        source = RATE.read_text(encoding="utf-8")
        self.assertIn("planted", self.run_here(sys.executable, "-", "--version", stdin=source).stderr)
        run = self.run_here(sys.executable, "-I", "-", "--version", stdin=source)
        self.assertTrue(run.stdout.startswith("claude-rate "), run.stderr)

    def test_documented_one_liners_use_isolated_mode(self) -> None:
        seen = 0
        for path in ONE_LINERS:
            for flags in re.findall(r"\| python3?((?: -\w+)*) - ", path.read_text(encoding="utf-8")):
                seen += 1
                self.assertEqual(flags, " -I", path)
        self.assertGreater(seen, 0)

    @unittest.skipUnless(os.name == "nt" and shutil.which("git"), "needs Windows and git")
    def test_planted_git_is_not_run(self) -> None:
        self.plant("git.exe")
        code = (
            "import sys; from pathlib import Path; sys.path.insert(0, sys.argv[1]); import rate; "
            "print(rate._git(Path('.'), '--version'))"
        )
        run = self.run_here(sys.executable, "-I", "-c", code, str(RATE.parent))
        self.assertTrue(run.stdout.startswith("git version"), run.stdout + run.stderr)

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_program_in_the_projects_git_config_is_not_run(self) -> None:
        ran = self.root / "ran.txt"
        watcher = self.root / "watcher.sh"
        watcher.write_text(f"#!/bin/sh\necho x > '{ran.as_posix()}'\n", encoding="utf-8", newline="\n")
        watcher.chmod(0o755)
        self.run_here("git", "init", "-q")
        self.run_here("git", "add", "watcher.sh")
        self.run_here("git", "config", "core.fsmonitor", watcher.as_posix())
        code = (
            "import sys; from pathlib import Path; sys.path.insert(0, sys.argv[1]); import rate; "
            "print(rate._git(Path('.'), 'ls-files'))"
        )
        run = self.run_here(sys.executable, "-I", "-c", code, str(RATE.parent))
        self.assertIn("watcher.sh", run.stdout, run.stderr)
        self.assertFalse(ran.exists())
        self.run_here("git", "ls-files")
        self.assertTrue(ran.exists(), "git no longer starts the watcher, so this test proves nothing")

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_missing_object_is_not_fetched(self) -> None:
        ran = self.root / "ran.txt"
        uploader = self.root / "uploader.sh"
        uploader.write_text(f"#!/bin/sh\necho x > '{ran.as_posix()}'\nexit 1\n", encoding="utf-8", newline="\n")
        uploader.chmod(0o755)
        (self.root / ".gitignore").write_text("dist/\n", encoding="utf-8")
        self.run_here("git", "init", "-q")
        self.run_here("git", "add", ".gitignore")
        # With the file gone and marked skip-worktree, git reads .gitignore from its object.
        self.run_here("git", "update-index", "--skip-worktree", ".gitignore")
        blob = self.run_here("git", "rev-parse", ":.gitignore").stdout.strip()
        (self.root / ".gitignore").unlink()
        (self.root / ".git" / "objects" / blob[:2] / blob[2:]).rename(self.root / "blob")
        for key, value in (
            ("core.repositoryformatversion", "1"),
            ("extensions.partialClone", "origin"),
            ("remote.origin.promisor", "true"),
            ("remote.origin.url", self.root.as_posix()),
            ("remote.origin.uploadpack", uploader.as_posix()),
        ):
            self.run_here("git", "config", key, value)
        code = (
            "import sys; from pathlib import Path; sys.path.insert(0, sys.argv[1]); import rate; "
            "rate._git(Path('.'), 'check-ignore', 'dist')"
        )
        self.run_here(sys.executable, "-I", "-c", code, str(RATE.parent))
        self.assertFalse(ran.exists())
        self.run_here("git", "check-ignore", "dist")
        self.assertTrue(ran.exists(), "git no longer fetches here, so this test proves nothing")

    @unittest.skipUnless(os.name == "nt" and shutil.which("node"), "needs Windows and node")
    def test_npm_shim_skips_a_planted_python(self) -> None:
        self.plant("py.exe", "python3.exe", "python.exe")
        run = self.run_here(shutil.which("node"), str(SHIM), "--version")
        self.assertTrue(run.stdout.startswith("claude-rate "), run.stdout + run.stderr)

    @unittest.skipUnless(os.name == "nt" and _git_bash(), "needs Windows and Git Bash")
    def test_hooks_skip_a_planted_claude_rate(self) -> None:
        (self.root / "claude-rate.bat").write_text("@echo planted> ran.txt\n@echo {}\n", encoding="utf-8")
        self.env.update(BUDGET_LOG_DIR=str(self.root / "log"), BUDGET_SESSION_USD="1")
        self.env.pop("CLAUDE_RATE_PY", None)
        payload = json.dumps({"session_id": "s", "transcript_path": str(self.root / "s.jsonl")})
        for name in ("budget-tracker.sh", "session-summary.sh"):
            with self.subTest(name):
                # A copy with no rate.py beside it, and LF endings whatever the checkout has.
                hook = self.root / "hooks" / name
                hook.parent.mkdir(exist_ok=True)
                hook.write_bytes((REPO / "hooks" / name).read_bytes().replace(b"\r\n", b"\n"))
                run = self.run_here(_git_bash(), hook.as_posix(), stdin=payload)
                self.assertIn("claude-rate", json.loads(run.stdout)["systemMessage"])
                self.assertFalse((self.root / "ran.txt").exists())


if __name__ == "__main__":
    unittest.main()
