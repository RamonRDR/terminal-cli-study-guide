"""Test the fixed M01 harness without executing arbitrary shell input."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts.m01_smoke import (CASE_NAMES, DATA, expected_fixture, fixed_commands,
                               prepare, require_state, snapshot, verify_case,
                               verify_search)


class FilesystemSmokeTests(unittest.TestCase):
    def test_fixed_case_inventory(self):
        for label in ("CMD", "Windows PowerShell", "PowerShell 7", "Bash", "Zsh"):
            self.assertEqual(tuple(fixed_commands(label)), CASE_NAMES)
        with self.assertRaises(ValueError):
            fixed_commands("unknown")

    def test_fixture_and_sentinel(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root)
            self.assertEqual(snapshot(root), expected_fixture())
            self.assertEqual((root / "workspace/keep.txt").read_bytes(),
                             DATA["workspace/keep.txt"])

    def test_unexpected_state_blocks_before_any_command(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root)
            (root / "workspace/disposable.txt").write_bytes(b"unexpected")
            with patch("scripts.m01_smoke.invoke") as invoke:
                with self.assertRaisesRegex(RuntimeError, "filesystem state"):
                    verify_case("Bash", ["bash", "-c"], "delete-safely", root)
                invoke.assert_not_called()

    def test_collision_blocks_creation(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root)
            (root / "draft").mkdir()
            with patch("scripts.m01_smoke.invoke") as invoke:
                with self.assertRaisesRegex(RuntimeError, "filesystem state"):
                    verify_case("Bash", ["bash", "-c"], "create-files", root)
                invoke.assert_not_called()

    def test_missing_preview_blocks_deletion(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root)
            with patch("scripts.m01_smoke.invoke", return_value="wrong target") as invoke:
                with self.assertRaisesRegex(RuntimeError, "preview"):
                    verify_case("Bash", ["bash", "-c"], "delete-safely", root)
                self.assertEqual(invoke.call_count, 1)
            require_state(root, expected_fixture())

    def test_search_membership(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root)
            results = [str(root / name) for name in DATA if name.endswith(".txt")]
            verify_search("\n".join(results), root)
            with self.assertRaisesRegex(RuntimeError, "search membership"):
                verify_search("\n".join(results[:-1]), root)


if __name__ == "__main__":
    unittest.main()
