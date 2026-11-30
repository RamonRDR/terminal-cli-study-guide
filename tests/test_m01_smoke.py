"""Test the fixed M01 harness without executing arbitrary shell input."""
from pathlib import Path
import stat
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from scripts.m01_smoke import (CASE_NAMES, DATA, expected_fixture, fixed_commands,
                               prepare, require_state, snapshot, verify_case,
                               verify_search, verify_metadata, verify_link_output)


TEST_LABEL = "CMD" if sys.platform == "win32" else "Bash"
TEST_PREFIX = ["cmd", "/d", "/c"] if sys.platform == "win32" else ["bash", "-c"]


class FilesystemSmokeTests(unittest.TestCase):
    def test_fixed_case_inventory(self):
        for label in ("CMD", "Windows PowerShell", "PowerShell 7", "Bash", "Zsh"):
            self.assertEqual(tuple(fixed_commands(label, "darwin" if label == "Zsh" else
                                                  "linux" if label == "Bash" else "win32")), CASE_NAMES)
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
                    verify_case(TEST_LABEL, TEST_PREFIX, "delete-safely", root)
                invoke.assert_not_called()

    def test_collision_blocks_creation(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root)
            (root / "draft").mkdir()
            with patch("scripts.m01_smoke.invoke") as invoke:
                with self.assertRaisesRegex(RuntimeError, "filesystem state"):
                    verify_case(TEST_LABEL, TEST_PREFIX, "create-files", root)
                invoke.assert_not_called()

    def test_missing_preview_blocks_deletion(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root)
            with patch("scripts.m01_smoke.invoke", return_value="wrong target") as invoke:
                with self.assertRaisesRegex(RuntimeError, "preview"):
                    verify_case(TEST_LABEL, TEST_PREFIX, "delete-safely", root)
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


    def test_metadata_positive_controls(self):
        for label, system, output in (
            ("CMD", "win32", "note.txt 15 --a--------"),
            ("Windows PowerShell", "win32", "note.txt|15|False|32"),
            ("PowerShell 7", "win32", "note.txt|15|False|128"),
            ("Bash", "linux", "workspace/note.txt|15|81a4"),
            ("Bash", "darwin", "workspace/note.txt|15|100644"),
            ("Zsh", "darwin", "workspace/note.txt|15|100600"),
        ):
            with self.subTest(label=label, system=system):
                verify_metadata(label, output, system)

    def test_metadata_rejects_wrong_identity_size_and_type(self):
        for label, system, outputs in (
            ("CMD", "win32", ("note.txt", "other-note.txt 15 --a--------",
                              "note.txt 14 --a--------", "note.txt 15 d----------",
                              "note.txt 15 ----------l")),
            ("Windows PowerShell", "win32", ("note.txt", "other-note.txt|15|False|32",
                              "note.txt|14|False|32", "note.txt|15|True|16",
                              "note.txt|15|False|1024")),
            ("PowerShell 7", "win32", ("note.txt", "other-note.txt|15|False|32",
                              "note.txt|14|False|32", "note.txt|15|False|16",
                              "note.txt|15|False|1056")),
            ("Bash", "linux", ("note.txt", "workspace/other-note.txt|15|81a4",
                              "workspace/note.txt|14|81a4", "workspace/note.txt|15|41ed",
                              "workspace/note.txt|15|a1ff")),
            ("Bash", "darwin", ("note.txt", "workspace/other-note.txt|15|100644",
                              "workspace/note.txt|14|100644", "workspace/note.txt|15|40755",
                              "workspace/note.txt|15|120777")),
            ("Zsh", "darwin", ("note.txt", "workspace/other-note.txt|15|100644",
                              "workspace/note.txt|14|100644", "workspace/note.txt|15|40755",
                              "workspace/note.txt|15|120777")),
        ):
            for output in outputs:
                with self.subTest(label=label, system=system, output=output):
                    with self.assertRaisesRegex(RuntimeError, "metadata evidence"):
                        verify_metadata(label, output, system)

    def test_posix_metadata_command_dialects(self):
        self.assertIn("stat -c", fixed_commands("Bash", "linux")["metadata-links"][0])
        for label in ("Bash", "Zsh"):
            self.assertIn("stat -f", fixed_commands(label, "darwin")["metadata-links"][0])

    def test_link_output_exact_type_and_target(self):
        for output in ("lrwxrwxrwx 1 runner runner 8 Nov 30 19:36 workspace/link.txt -> note.txt",
                       "lrwxr-xr-x  1 runner  staff  8 Nov 30 19:36 workspace/link.txt -> note.txt"):
            verify_link_output(output)
        for output in ("link.txt note.txt",
                       "-rw-r--r-- 1 runner runner 8 Nov 30 19:36 workspace/link.txt -> note.txt",
                       "lrwxrwxrwx 1 runner runner 8 Nov 30 19:36 workspace/link.txt -> other-note.txt",
                       "lrwxrwxrwx 1 runner runner 8 Nov 30 19:36 workspace/other-link.txt -> note.txt",
                       "lrwxrwxrwx 1 runner runner 8 Nov 30 19:36 workspace/link.txt -> ../note.txt"):
            with self.subTest(output=output):
                with self.assertRaisesRegex(RuntimeError, "link evidence"):
                    verify_link_output(output)

    def test_directory_substitution_blocks_deletion(self):
        with tempfile.TemporaryDirectory() as folder:
            top = Path(folder).resolve()
            root = top / "lab"
            root.mkdir()
            outside = top / "outside.txt"
            outside.write_bytes(b"outside sentinel")
            prepare(root)
            target = root / "workspace/disposable.txt"
            target.unlink()
            target.mkdir()
            child = target / "inside.txt"
            child.write_bytes(b"inside sentinel")
            with patch("scripts.m01_smoke.invoke") as invoke:
                with self.assertRaisesRegex(RuntimeError, "filesystem state"):
                    verify_case(TEST_LABEL, TEST_PREFIX, "delete-safely", root)
                invoke.assert_not_called()
            self.assertEqual(outside.read_bytes(), b"outside sentinel")
            self.assertEqual(child.read_bytes(), b"inside sentinel")
            self.assertEqual((root / "workspace/keep.txt").read_bytes(),
                             DATA["workspace/keep.txt"])

    def test_symlink_substitution_blocks_deletion(self):
        with tempfile.TemporaryDirectory() as folder:
            top = Path(folder).resolve()
            root = top / "lab"
            root.mkdir()
            outside = top / "outside.txt"
            outside.write_bytes(b"outside sentinel")
            prepare(root)
            target = root / "workspace/disposable.txt"
            target.unlink()

            def check():
                with patch("scripts.m01_smoke.invoke") as invoke:
                    with self.assertRaises(RuntimeError):
                        verify_case(TEST_LABEL, TEST_PREFIX, "delete-safely", root)
                    invoke.assert_not_called()

            try:
                target.symlink_to(outside)
            except OSError:
                # Windows privilege/developer-mode fallback: exercise the lstat
                # classification without claiming actual link creation.
                target.write_bytes(DATA["workspace/disposable.txt"])
                real_lstat = Path.lstat
                def fake_lstat(path):
                    return (SimpleNamespace(st_mode=stat.S_IFLNK,
                                            st_file_attributes=0, st_reparse_tag=0)
                            if path == target else real_lstat(path))
                with patch.object(Path, "lstat", fake_lstat), \
                     patch.object(Path, "readlink", return_value=outside):
                    print("M01 symlink regression: mocked classification (creation unavailable)")
                    check()
            else:
                print("M01 symlink regression: real temporary symlink")
                check()
            self.assertEqual(outside.read_bytes(), b"outside sentinel")
            self.assertEqual((root / "workspace/keep.txt").read_bytes(),
                             DATA["workspace/keep.txt"])

    def test_junction_classification_blocks_before_command(self):
        with tempfile.TemporaryDirectory() as folder:
            top = Path(folder).resolve()
            root = top / "lab"
            root.mkdir()
            outside = top / "outside.txt"
            outside.write_bytes(b"outside sentinel")
            prepare(root)
            parent = root / "workspace"
            # Deterministic classification test on all OSes, not a real junction.
            with patch("scripts.m01_smoke.junction", side_effect=lambda p: p == parent), \
                 patch("scripts.m01_smoke.invoke") as invoke:
                with self.assertRaisesRegex(RuntimeError, "junction"):
                    verify_case(TEST_LABEL, TEST_PREFIX, "delete-safely", root)
                invoke.assert_not_called()
            self.assertEqual(outside.read_bytes(), b"outside sentinel")
            require_state(root, expected_fixture())

    def test_reparse_attribute_blocks_before_command(self):
        with tempfile.TemporaryDirectory() as folder:
            top = Path(folder).resolve()
            root = top / "lab"
            root.mkdir()
            outside = top / "outside.txt"
            outside.write_bytes(b"outside sentinel")
            prepare(root)
            target = root / "workspace/disposable.txt"
            real_lstat = Path.lstat
            def fake_lstat(path):
                if path == target:
                    return SimpleNamespace(st_mode=stat.S_IFREG,
                                           st_file_attributes=stat.FILE_ATTRIBUTE_REPARSE_POINT,
                                           st_reparse_tag=0)
                return real_lstat(path)
            with patch.object(Path, "lstat", fake_lstat), \
                 patch("scripts.m01_smoke.invoke") as invoke:
                with self.assertRaisesRegex(RuntimeError, "reparse point"):
                    verify_case(TEST_LABEL, TEST_PREFIX, "delete-safely", root)
                invoke.assert_not_called()
            self.assertEqual(outside.read_bytes(), b"outside sentinel")
            require_state(root, expected_fixture())

    def test_copy_destination_collision_blocks_before_command(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root)
            dest = root / "workspace/copy.txt"
            dest.write_bytes(b"existing destination")
            with patch("scripts.m01_smoke.invoke") as invoke:
                with self.assertRaisesRegex(RuntimeError, "filesystem state"):
                    verify_case(TEST_LABEL, TEST_PREFIX, "copy-move", root)
                invoke.assert_not_called()
            self.assertEqual(dest.read_bytes(), b"existing destination")
            self.assertEqual((root / "workspace/note.txt").read_bytes(),
                             DATA["workspace/note.txt"])


if __name__ == "__main__":
    unittest.main()
