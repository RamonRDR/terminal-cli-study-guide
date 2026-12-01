"""Regression controls for fixed M02 cases; no arbitrary learner commands."""
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from scripts.m02_smoke import (
    CASE_NAMES, BOM, CRLF, UTF8, Step, fixture, fixed_cases, prepare,
    redirected_bytes, verify_case, verify_lines, verify_result,
)

LABELS = ("Bash", "Zsh", "CMD", "Windows PowerShell", "PowerShell 7")


def result(stdout=b"", stderr=b"", code=0):
    return SimpleNamespace(stdout=stdout, stderr=stderr, returncode=code)


class TextProcessingTests(unittest.TestCase):
    def test_fixed_inventory(self):
        for label in LABELS:
            self.assertEqual(tuple(fixed_cases(label)), CASE_NAMES)
            self.assertTrue(all(steps for steps in fixed_cases(label).values()))
        with self.assertRaises(ValueError):
            fixed_cases("unsupported")

    def test_ordered_console_records(self):
        for label in LABELS:
            verify_lines(label, b"beta\nbeta\n", ("beta", "beta"))
            for raw in (b"beta\n", b"beta\nbeta", b" beta\nbeta\n",
                        b"beta\nbeta \n", b"beta\nbeta\n\n", b"beta\r\nbeta\n",
                        b"beta\r beta\n", b"beta\nbeta\nother\n"):
                with self.subTest(label=label, raw=raw):
                    with self.assertRaisesRegex(RuntimeError, "stream records"):
                        verify_lines(label, raw, ("beta", "beta"))
            if label in ("CMD", "Windows PowerShell", "PowerShell 7"):
                verify_lines(label, b"beta\r\nbeta\r\n", ("beta", "beta"))
            else:
                with self.assertRaises(RuntimeError):
                    verify_lines(label, b"beta\r\nbeta\r\n", ("beta", "beta"))

    def test_independent_status_and_streams(self):
        step = Step("fixed", ("out",), ("err",))
        verify_result("Bash", step, result(b"out\n", b"err\n"))
        for bad in (result(b"out\n", b"err\n", 1), result(b"err\n", b"out\n"),
                    result(b"out\nerr\n"), result(b"out\n", b"err\nextra\n")):
            with self.assertRaises(RuntimeError):
                verify_result("Bash", step, bad)
        verify_result("Bash", Step("fixed", code=1), result(code=1))
        for bad in (result(), result(code=2), result(b"match\n", code=1),
                    result(stderr=b"error\n", code=1)):
            with self.assertRaises(RuntimeError):
                verify_result("Bash", Step("fixed", code=1), bad)

    def test_hex_records(self):
        for raw, expected in ((b" 63 61 66 c3 a9 0a\n", UTF8),
                              (b"ef bb bf 63 61 66 C3 A9 0A \n", BOM),
                              (b"\t63 61 66 c3 a9 0d 0a\n", CRLF)):
            verify_result("Bash", Step("fixed", hex_bytes=expected), result(raw))
        for raw in (b"63 61 66 c3 a9 0a", b"63 61 66 c3 a9 0a\n\n",
                    b"636166c3a90a\n", b"63 61 66 c3 a9 0d 0a\n",
                    b"63 61 66 c3 a9 zz\n", b"63 61 66 c3 a9 0a\n00\n",
                    b"prefix 63 61 66 c3 a9 0a\n"):
            with self.assertRaises(RuntimeError):
                verify_result("Bash", Step("fixed", hex_bytes=UTF8), result(raw))

    def test_redirected_byte_contract(self):
        expected = {
            "Bash": b"alpha\nbeta\n", "Zsh": b"alpha\nbeta\n",
            "CMD": b"alpha\r\nbeta\r\n", "PowerShell 7": b"alpha\r\nbeta\r\n",
            "Windows PowerShell": b"\xff\xfe" + "alpha\r\nbeta\r\n".encode("utf-16-le"),
        }
        for label, value in expected.items():
            self.assertEqual(redirected_bytes(label, "alpha", "beta"), value)
            steps = fixed_cases(label)["redirection"]
            self.assertEqual(steps[1].writes, (("out.txt", value),))
            self.assertEqual(steps[0].writes, steps[2].writes)

    def test_collision_before_command(self):
        for label in LABELS:
            with tempfile.TemporaryDirectory() as folder:
                root = Path(folder).resolve()
                prepare(root, label)
                (root / "out.txt").write_bytes(b"existing")
                with patch("scripts.m02_smoke.invoke") as invoke:
                    with self.assertRaisesRegex(RuntimeError, "filesystem state"):
                        verify_case(label, [], "redirection", root)
                    invoke.assert_not_called()
                self.assertEqual((root / "out.txt").read_bytes(), b"existing")

    def test_unexpected_effects_stop_next_command(self):
        for label in LABELS:
            for bad in (b"wrong", b"alpha\nextra\n"):
                with tempfile.TemporaryDirectory() as folder:
                    root = Path(folder).resolve()
                    prepare(root, label)

                    def wrong(*args):
                        (root / "out.txt").write_bytes(bad)
                        return result()

                    with patch("scripts.m02_smoke.invoke", side_effect=wrong) as invoke:
                        with self.assertRaisesRegex(RuntimeError, "filesystem state"):
                            verify_case(label, [], "redirection", root)
                        self.assertEqual(invoke.call_count, 1)
                    self.assertEqual((root / "sentinel.txt").read_bytes(),
                                     fixture(label)["sentinel.txt"][1])

    def test_mutation_of_source_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root, "Bash")

            def wrong(*args):
                (root / "records.txt").write_bytes(b"changed")
                return result(b"beta\nalpha\nbeta\ngamma\n")

            with patch("scripts.m02_smoke.invoke", side_effect=wrong) as invoke:
                with self.assertRaisesRegex(RuntimeError, "filesystem state"):
                    verify_case("Bash", [], "streams", root)
                self.assertEqual(invoke.call_count, 1)

    def test_directory_target_and_external_sentinel(self):
        with tempfile.TemporaryDirectory() as folder:
            top = Path(folder).resolve()
            root = top / "lab"
            root.mkdir()
            outside = top / "outside.txt"
            outside.write_bytes(b"outside sentinel")
            prepare(root, "Bash")
            (root / "out.txt").mkdir()
            with patch("scripts.m02_smoke.invoke") as invoke:
                with self.assertRaisesRegex(RuntimeError, "filesystem state"):
                    verify_case("Bash", [], "redirection", root)
                invoke.assert_not_called()
            self.assertEqual(outside.read_bytes(), b"outside sentinel")

    def test_real_byte_writer_no_universal_newline_translation(self):
        for raw in (b"beta\n", b"beta\r\n", b"beta\r", b"\xff", b""):
            with self.subTest(raw=raw):
                command = "import sys; sys.stdout.buffer.write(" + repr(raw) + ")"
                observed = subprocess.run([sys.executable, "-c", command],
                                          capture_output=True, check=True, timeout=15)
                self.assertEqual(observed.stdout, raw)

    def test_symlink_output_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            top = Path(folder).resolve()
            root = top / "lab"
            root.mkdir()
            outside = top / "outside.txt"
            outside.write_bytes(b"outside sentinel")
            prepare(root, "Bash")
            link = root / "out.txt"
            try:
                link.symlink_to(outside)
            except OSError:
                # Use deterministic reparse classification when OS privilege
                # prevents a real link. Do not claim actual Windows creation.
                from scripts import m01_smoke
                link.write_bytes(b"not a link")
                with patch.object(m01_smoke, "junction", side_effect=lambda p: p == link):
                    with patch("scripts.m02_smoke.invoke") as invoke:
                        with self.assertRaises(RuntimeError):
                            verify_case("Bash", [], "redirection", root)
                        invoke.assert_not_called()
            else:
                with patch("scripts.m02_smoke.invoke") as invoke:
                    with self.assertRaises(RuntimeError):
                        verify_case("Bash", [], "redirection", root)
                    invoke.assert_not_called()
            self.assertEqual(outside.read_bytes(), b"outside sentinel")


if __name__ == "__main__":
    unittest.main()
