"""Run locally with python3 -B test_check_parent.py. Uses only a temporary Git origin."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from check_parent import check

PARENT = "codex/studio-refresh"
CHILD = PARENT + "--alerts"
OTHER = "codex/audio"
SHA = "a" * 40
REGISTRY = PARENT + "\n" + OTHER


class Destinations(unittest.TestCase):
    def test_allowed(self):
        self.assertEqual(check(CHILD, PARENT, SHA, True, REGISTRY), PARENT)
        self.assertEqual(check(PARENT + "-legacy", PARENT, SHA, True, REGISTRY), PARENT)
        self.assertEqual(check(PARENT, "dev", SHA, True, PARENT + "@" + SHA), PARENT)
        self.assertIsNone(check("codex/standalone", "dev", SHA, True, REGISTRY))
        self.assertIsNone(check("dev", "main", SHA, True, ""))
        self.assertIsNone(check("codex/studio-refreshed", "dev", SHA, True, REGISTRY))

    def test_rejected(self):
        for head, base, local, registry in [
            (CHILD, "dev", True, REGISTRY),
            (CHILD, "main", True, REGISTRY),
            (CHILD, OTHER, True, REGISTRY),
            (CHILD, PARENT, False, REGISTRY),
            (CHILD, "dev", True, ""),
            (CHILD, PARENT, True, PARENT + "@" + SHA),
            (PARENT + "-legacy", "dev", True, REGISTRY),
            (PARENT + "--", PARENT, True, REGISTRY),
            (PARENT, "dev", True, REGISTRY),
            (PARENT, "dev", True, PARENT + "@" + "b"*40),
            (PARENT, "main", True, PARENT + "@" + SHA),
            (PARENT, "dev", False, PARENT + "@" + SHA),
            ("codex/unrelated", PARENT, True, REGISTRY),
            (CHILD, PARENT, True, REGISTRY + " " + PARENT),
            (CHILD, PARENT, True, REGISTRY + " codex/studio"),
            (CHILD, PARENT, True, "invalid"),
        ]:
            with self.subTest(head=head, base=base, registry=registry), self.assertRaises(ValueError):
                check(head, base, SHA, local, registry)

    def test_preflight_checks_real_refs_without_modifying_them(self):
        with tempfile.TemporaryDirectory() as tmp:
            def git(*args):
                return subprocess.check_output(
                    ["git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                     "-c", "commit.gpgsign=false", *args], cwd=tmp, text=True).strip()

            def preflight(head, base, registry, *flags):
                return subprocess.run(
                    [sys.executable, "-B", str(Path(__file__).with_name("check_parent.py").resolve()),
                     "--parent", PARENT, "--head", head, "--base", base, *flags],
                    cwd=tmp, capture_output=True, text=True,
                    env=dict(os.environ, DORIS_PARENT_BRANCHES=registry)).returncode

            git("init", "-q", "-b", "dev")
            git("remote", "add", "origin", tmp)
            git("commit", "-qm", "base", "--allow-empty")
            git("switch", "-qc", PARENT)
            git("commit", "-qm", "integrated", "--allow-empty")
            approved = PARENT + "@" + git("rev-parse", "HEAD")
            git("switch", "-qc", CHILD)
            git("commit", "-qm", "child", "--allow-empty")
            before = git("show-ref")
            self.assertEqual(preflight(CHILD, PARENT, REGISTRY), 0)
            self.assertNotEqual(preflight(CHILD, "dev", REGISTRY), 0)
            self.assertNotEqual(preflight(PARENT + "--missing", PARENT, REGISTRY), 0)
            self.assertNotEqual(preflight(PARENT, "dev", approved), 0)
            self.assertEqual(preflight(PARENT, "dev", approved, "--integration-authorised"), 0)
            self.assertEqual(git("show-ref"), before)
            git("branch", "-f", PARENT, CHILD)
            self.assertNotEqual(preflight(PARENT, "dev", approved, "--integration-authorised"), 0)


if __name__ == "__main__":
    unittest.main()
