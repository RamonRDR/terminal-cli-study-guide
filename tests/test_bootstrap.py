import subprocess
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

from scripts.validate import (SECRET, PRIVATE_DRIVE, required_groups, safe_target,
                              validate, confined_regular, tracked_regular_files)
from scripts.shell_smoke import MARKER, cases, run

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


    def test_version_probes_match_shells(self):
        expected = {
            "win32": [["cmd.exe", "/d", "/c", "ver"],
                      ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", "$PSVersionTable.PSVersion.ToString()"],
                      ["pwsh", "-NoProfile", "-NonInteractive", "-Command", "$PSVersionTable.PSVersion.ToString()"]],
            "darwin": [["zsh", "--version"], ["bash", "--version"]],
            "linux": [["bash", "--version"]],
        }
        for platform_id, probes in expected.items():
            with self.subTest(platform_id=platform_id):
                entries = cases(platform_id)
                self.assertEqual([entry[2] for entry in entries], probes)
                self.assertTrue(all(smoke[0] == version[0] for _, smoke, version in entries))

    def test_version_and_smoke_use_same_executable(self):
        # Use an ordinary fixture as the resolved executable; subprocess is mocked.
        with tempfile.TemporaryDirectory() as tmp:
            executable = Path(tmp) / "fake-shell"
            executable.touch()
            responses = [
                subprocess.CompletedProcess([], 0, "GNU bash, version 5.2\n", ""),
                subprocess.CompletedProcess([], 0, MARKER + "\n", ""),
            ]
            with patch("scripts.shell_smoke.shutil.which", return_value=str(executable)), \
                 patch("scripts.shell_smoke.subprocess.run", side_effect=responses) as invoke, \
                 patch("scripts.shell_smoke.platform.platform", return_value="fixture-OS"), \
                 patch("builtins.print") as output:
                run("linux")
            self.assertEqual(invoke.call_count, 2)
            first, second = invoke.call_args_list
            self.assertEqual(first.args[0], [str(executable.resolve()), "--version"])
            self.assertEqual(second.args[0][0], first.args[0][0])
            self.assertEqual(first.kwargs["cwd"], second.kwargs["cwd"])
            self.assertEqual(first.kwargs["timeout"], 15)
            self.assertTrue(first.kwargs["check"])
            self.assertIn("Bash: shell version=GNU bash, version 5.2",
                          [call.args[0] for call in output.call_args_list])

    def test_missing_version_fails_before_smoke(self):
        with tempfile.TemporaryDirectory() as tmp:
            executable = Path(tmp) / "fake-shell"
            executable.touch()
            with patch("scripts.shell_smoke.shutil.which", return_value=str(executable)), \
                 patch("scripts.shell_smoke.subprocess.run",
                       return_value=subprocess.CompletedProcess([], 0, "\n", "")) as invoke, \
                 patch("scripts.shell_smoke.platform.platform", return_value="fixture-OS"), \
                 patch("builtins.print"):
                with self.assertRaisesRegex(RuntimeError, "version evidence"):
                    run("linux")
            self.assertEqual(invoke.call_count, 1)

    def test_path_preflight_rejects_nonregular_and_escape(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / "plain.md").write_text("# fixture", encoding="utf-8")
            (root / "directory").mkdir()
            self.assertTrue(confined_regular(root, "plain.md"))
            for bad in ("directory", "missing", "../outside.md", "/plain.md",
                        "directory/../plain.md", "C:/plain.md", "directory\\plain.md"):
                with self.subTest(bad=bad):
                    self.assertFalse(confined_regular(root, bad))

    def test_git_symlink_modes_rejected_before_content_read(self):
        # Simulate core.symlinks=false: index says symlink, working tree is
        # a regular text file. Works without symlink privileges on Windows.
        for relative in ("docs/localized/README.pt-BR.md", "LICENSE"):
            with self.subTest(relative=relative), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp).resolve()
                subprocess.run(["git", "init", "-q"], cwd=root, check=True,
                               capture_output=True)
                fixture = root / relative
                fixture.parent.mkdir(parents=True, exist_ok=True)
                fixture.write_text("synthetic-link-target", encoding="utf-8")
                oid = subprocess.run(["git", "hash-object", "-w", "--stdin"],
                                     cwd=root, input=b"synthetic-link-target",
                                     check=True, capture_output=True).stdout.decode().strip()
                subprocess.run(["git", "update-index", "--add", "--cacheinfo",
                                "120000," + oid + "," + relative],
                               cwd=root, check=True, capture_output=True)
                self.assertTrue(fixture.is_file())
                _, preflight_errors = tracked_regular_files(root)
                self.assertIn("unsupported Git mode 120000: " + relative, preflight_errors)
                with patch.object(Path, "read_text", side_effect=AssertionError("premature read")):
                    errors, count = validate(root)
                self.assertIn("unsupported Git mode 120000: " + relative, errors)
                self.assertEqual(count, 0)

    def test_missing_required_files_fail_before_read(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            subprocess.run(["git", "init", "-q"], cwd=root, check=True,
                           capture_output=True)
            (root / "LICENSE").write_text("MIT License", encoding="utf-8")
            subprocess.run(["git", "add", "LICENSE"], cwd=root, check=True,
                           capture_output=True)
            with patch.object(Path, "read_text", side_effect=AssertionError("premature read")):
                errors, count = validate(root)
            self.assertIn("missing tracked locale: README.md", errors)
            self.assertEqual(count, 0)


if __name__ == "__main__":
    unittest.main()
