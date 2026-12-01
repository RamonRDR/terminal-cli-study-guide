"""Test the fixed M01 harness without executing arbitrary shell input."""
import os
from pathlib import Path
import stat
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from scripts.m01_smoke import (CASE_NAMES, DATA, expected_fixture, fixed_commands,
                               invoke, prepare, require_state, snapshot, verify_case,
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
        for label, system, flag in (("Bash", "linux", "stat -c"),
                                    ("Bash", "darwin", "stat -f"),
                                    ("Zsh", "darwin", "stat -f")):
            commands = fixed_commands(label, system)["metadata-links"]
            self.assertEqual(len(commands), 4)
            self.assertIn(flag, commands[0])
            self.assertIn(flag, commands[2])
            self.assertNotIn("-L", commands[2])
            self.assertEqual(commands[3], "readlink -n workspace/link.txt")

    def test_link_output_exact_type_and_target(self):
        for system, mode in (("linux", "a1ff"), ("darwin", "120777")):
            record = "workspace/link.txt|" + mode
            verify_link_output(record, b"note.txt", system)
            for wrong_mode, wrong_target in (
                (record, b"other workspace/link.txt -> note.txt"),
                (record, b"note.txt\n"),
                (record, b"note.txt "),
                (record, b"../note.txt"),
                (record, b"other-note.txt"),
                (record, b""),
                ("workspace/other-link.txt|" + mode, b"note.txt"),
                ("other workspace/link.txt|" + mode, b"note.txt"),
                (record + "\n" + record, b"note.txt"),
                (record + "\n", b"note.txt"),
                ("workspace/link.txt|0" + mode, b"note.txt"),
                ("workspace/link.txt|" + ("81a4" if system == "linux" else "100644"), b"note.txt"),
                ("lrwxrwxrwx 1 runner runner 8 workspace/link.txt -> note.txt", b"note.txt"),
            ):
                with self.subTest(system=system, mode=wrong_mode, target=wrong_target):
                    with self.assertRaisesRegex(RuntimeError, "link evidence"):
                        verify_link_output(wrong_mode, wrong_target, system)

    def test_fixed_metadata_format_rejects_malformed_attributes(self):
        verify_metadata("CMD", "note.txt 15 -----------", "win32")
        for output in ("note.txt 15 -garbage", "note.txt 15 --a-------",
                       "note.txt 15 --a---------", "note.txt 15 --------l--",
                       "note.txt 15 --a--------\n", "note.txt 15 --a-------- "):
            with self.subTest(output=output):
                with self.assertRaisesRegex(RuntimeError, "metadata evidence"):
                    verify_metadata("CMD", output, "win32")
        for label in ("Windows PowerShell", "PowerShell 7"):
            for attrs in ("0", "8", "64", "160", "2147483648", "32\n", "32 "):
                with self.subTest(label=label, attrs=attrs):
                    with self.assertRaisesRegex(RuntimeError, "metadata evidence"):
                        verify_metadata(label, "note.txt|15|False|" + attrs, "win32")
        for label, system, mode in (("Bash", "linux", "81a4"),
                                    ("Bash", "darwin", "100644"),
                                    ("Zsh", "darwin", "100644")):
            for invalid in ("0" + mode, mode + "\n", mode + " "):
                with self.subTest(label=label, system=system, invalid=invalid):
                    with self.assertRaisesRegex(RuntimeError, "metadata evidence"):
                        verify_metadata(label, "workspace/note.txt|15|" + invalid, system)

    def test_exact_output_preserves_target_whitespace(self):
        positives = (
            ("Bash", b"note.txt\n", "note.txt"),
            ("Bash", b"note.txt \n", "note.txt "),
            ("Bash", b" note.txt\n", " note.txt"),
            ("Bash", b"", ""),
            ("CMD", b"note.txt\r\n", "note.txt"),
            ("CMD", b"note.txt\n", "note.txt"),
            ("Windows PowerShell", b"note.txt\r\n", "note.txt"),
            ("PowerShell 7", b"note.txt\n", "note.txt"),
        )
        negatives = (
            ("Bash", b"note.txt\r\n"),
            ("Bash", b"note.txt\n\n"),
            ("Bash", b"note.txt\r\n\n"),
            ("Bash", b"note.txt\r"),
            ("Bash", b"note.txt"),
            ("Bash", b"\xff\n"),
            ("Bash", b"note.txt\rinside\n"),
            ("CMD", b"note.txt\r\r\n"),
            ("CMD", b"note.txt\r\n\r\n"),
            ("CMD", b"note.txt\n\n"),
            ("Windows PowerShell", b"note.txt\r"),
            ("PowerShell 7", b"note.txt\rinside\n"),
            ("PowerShell 7", b"\xff\r\n"),
        )
        for label, raw, expected in positives:
            with self.subTest(label=label, raw=raw):
                result = SimpleNamespace(returncode=0, stdout=raw, stderr=b"")
                with patch("scripts.m01_smoke.subprocess.run", return_value=result) as run:
                    self.assertEqual(invoke(label, ["shell", "-c"], "fixed", Path("."),
                                            exact_output=True), expected)
                    self.assertIs(run.call_args.kwargs["text"], False)
        for label, raw in negatives:
            with self.subTest(label=label, raw=raw):
                result = SimpleNamespace(returncode=0, stdout=raw, stderr=b"")
                with patch("scripts.m01_smoke.subprocess.run", return_value=result):
                    with self.assertRaises(RuntimeError):
                        invoke(label, ["shell", "-c"], "fixed", Path("."), exact_output=True)

    def test_real_exact_output_transport(self):
        # Use Python as a literal byte writer: exercise subprocess transport,
        # not mocked text output, on every CI operating system.
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            for label in ("Bash", "CMD"):
                for raw in (b"note.txt\n", b"note.txt\r\n", b"note.txt\r\r\n",
                            b"note.txt\n\n", b"note.txt", b"\xff\n", b"",
                            b"note.txt \n"):
                    with self.subTest(label=label, raw=raw):
                        command = "import sys; sys.stdout.buffer.write(" + repr(raw) + ")"
                        prefix = [sys.executable, "-c"]
                        if raw in (b"note.txt\n", b"", b"note.txt \n") or (
                                label == "CMD" and raw == b"note.txt\r\n"):
                            self.assertEqual(invoke(label, prefix, command, root,
                                                    exact_output=True),
                                             raw.rstrip(b"\r\n").decode("ascii"))
                        else:
                            with self.assertRaises(RuntimeError):
                                invoke(label, prefix, command, root, exact_output=True)
            # Non-metadata text-mode behavior must remain unchanged.
            self.assertEqual(invoke("Bash", [sys.executable, "-c"],
                                    "import sys; sys.stdout.buffer.write(b' text \\r\\n')",
                                    root), "text")
            if sys.platform == "darwin" or sys.platform.startswith("linux"):
                prepare(root)
                link = root / "workspace/link.txt"
                commands = fixed_commands("Bash")["metadata-links"]
                prefix = ["bash", "--noprofile", "--norc", "-c"]
                for target in ("note.txt", "note.txt\r", "note.txt\n", "note.txt\r\n",
                               "note.txt ", " note.txt", "other workspace/link.txt -> note.txt",
                               "../note.txt", "./note.txt", "note.txt\t", "note.txt\n\n",
                               "note.txt\x7f", "noté.txt", "a//note.txt"):
                    with self.subTest(target=target):
                        os.symlink(target, link)
                        try:
                            mode = invoke("Bash", prefix, commands[2], root, exact_output=True)
                            raw = invoke("Bash", prefix, commands[3], root, raw_target=True)
                            self.assertEqual(raw, os.fsencode(target))
                            self.assertEqual(snapshot(root)["workspace/link.txt"], ("link", target))
                            expected = expected_fixture()
                            expected["workspace/link.txt"] = ("link", "note.txt")
                            if target == "note.txt":
                                verify_link_output(mode, raw)
                                require_state(root, expected)
                            else:
                                with self.assertRaisesRegex(RuntimeError, "link evidence"):
                                    verify_link_output(mode, raw)
                                with self.assertRaisesRegex(RuntimeError, "filesystem state"):
                                    require_state(root, expected)
                        finally:
                            link.unlink()
                require_state(root, expected_fixture())
                print("M01 exact transport: fourteen real POSIX symlink target controls")
            else:
                print("M01 exact transport: real byte writer; POSIX symlink targets not applicable")

    def test_raw_target_transport_is_literal(self):
        for raw in (b"note.txt", b"note.txt\n", b"note.txt\r", b"note.txt\r\n",
                    b"note.txt ", b" note.txt", b"", b"\xff", b"note.txt\x00",
                    b"./note.txt", b"note.txt\n\n"):
            with self.subTest(raw=raw):
                result = SimpleNamespace(returncode=0, stdout=raw, stderr=b"")
                with patch("scripts.m01_smoke.subprocess.run", return_value=result) as run:
                    actual = invoke("Bash", ["shell", "-c"], "readlink -n workspace/link.txt",
                                    Path("."), raw_target=True)
                    self.assertEqual(actual, raw)
                    self.assertIs(run.call_args.kwargs["text"], False)
                if raw == b"note.txt":
                    verify_link_output("workspace/link.txt|a1ff", actual, "linux")
                else:
                    with self.assertRaisesRegex(RuntimeError, "link evidence"):
                        verify_link_output("workspace/link.txt|a1ff", actual, "linux")
        with self.assertRaisesRegex(ValueError, "mutually exclusive"):
            invoke("Bash", ["shell", "-c"], "fixed", Path("."),
                   exact_output=True, raw_target=True)

    def test_bsd_mode_bounds(self):
        for mode in ("100644", "107777"):
            verify_metadata("Bash", "workspace/note.txt|15|" + mode, "darwin")
        for mode in ("120755", "120777"):
            verify_link_output("workspace/link.txt|" + mode, b"note.txt", "darwin")
        for mode in ("300644", "500644", "700644", "200644", "400644", "600644"):
            with self.subTest(mode=mode):
                with self.assertRaisesRegex(RuntimeError, "metadata evidence"):
                    verify_metadata("Bash", "workspace/note.txt|15|" + mode, "darwin")
        for mode in ("320755", "520755", "720755", "220755", "420755", "620755"):
            with self.subTest(mode=mode):
                with self.assertRaisesRegex(RuntimeError, "link evidence"):
                    verify_link_output("workspace/link.txt|" + mode, b"note.txt", "darwin")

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
                     patch("scripts.m01_smoke.os.readlink", return_value=str(outside)):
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
