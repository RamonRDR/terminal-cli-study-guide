import tempfile
import unittest
from pathlib import Path

from scripts.validate import ROOT, SECRET, PRIVATE_DRIVE, required_groups, safe_target, validate
from scripts.shell_smoke import cases

class BootstrapTests(unittest.TestCase):
    def test_repository(self):
        errors, count = validate()
        self.assertEqual(errors, [])
        self.assertGreater(count, 0)

    def test_unique_locale_paths(self):
        groups = list(required_groups())
        paths = [p for group in groups for p in group]
        self.assertEqual(len(paths), len(set(paths)))
        self.assertTrue(all(len(group) == 3 for group in groups))

    def test_links_confined(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            root = base / "repo"
            root.mkdir()
            source = root / "README.md"
            source.write_text("# Hello", encoding="utf-8")
            (base / "outside.md").write_text("outside", encoding="utf-8")
            self.assertTrue(safe_target(root, source, "README.md"))
            self.assertFalse(safe_target(root, source, "../outside.md"))
            self.assertFalse(safe_target(root, source, "%2e%2e/outside.md"))
            self.assertFalse(safe_target(root, source, "missing.md"))
            self.assertFalse(safe_target(root, source, "/README.md"))
            self.assertFalse(safe_target(root, source, "file:///tmp/test"))
            self.assertTrue(safe_target(root, source, "https://example.com"))

    def test_secret_heuristic(self):
        self.assertIsNotNone(SECRET.search("ghp_" + "a" * 36))
        self.assertIsNotNone(SECRET.search("-----BEGIN " + "PRIVATE KEY-----"))
        self.assertIsNone(SECRET.search("example-token"))

    def test_private_drive_heuristic(self):
        self.assertIsNotNone(PRIVATE_DRIVE.search("https://" + "docs.google.com/document/d/example"))
        self.assertIsNone(PRIVATE_DRIVE.search("https://github.com/example"))

    def test_shell_scope(self):
        self.assertEqual([x[0] for x in cases("win32")], ["CMD", "Windows PowerShell", "PowerShell 7"])
        self.assertEqual([x[0] for x in cases("darwin")], ["Zsh", "Bash"])
        self.assertEqual([x[0] for x in cases("linux")], ["Bash"])
        with self.assertRaises(ValueError):
            cases("unknown")

if __name__ == "__main__":
    unittest.main()
