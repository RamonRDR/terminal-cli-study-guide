"""Regression controls for fixed M02 cases; no arbitrary learner commands."""
from pathlib import Path
import os
import re
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from scripts.shell_smoke import cases
from scripts.m02_smoke import (
    CASE_NAMES, BOM, CRLF, UTF8, CONTRAST, Step, contrast_cases, fixture,
    fixed_cases, original_cases, prepare, require_state,
    cmd_command_line, invoke, redirected_bytes, verify_case, verify_lines, verify_result,
)

LABELS = ("Bash", "Zsh", "CMD", "Windows PowerShell", "PowerShell 7")


def result(stdout=b"", stderr=b"", code=0):
    return SimpleNamespace(stdout=stdout, stderr=stderr, returncode=code)


class TextProcessingTests(unittest.TestCase):
    def test_fixed_inventory(self):
        for label in LABELS:
            self.assertEqual(tuple(fixed_cases(label)), CASE_NAMES)
            self.assertTrue(all(steps for steps in fixed_cases(label).values()))
            original = original_cases(label)
            self.assertEqual(sum(map(len, original.values())),
                             24 if label in ("Bash", "Zsh") else 19 if label == "CMD" else 21)
            self.assertEqual(sum(map(len, contrast_cases(label).values())), 10)
            for name, steps in original.items():
                self.assertEqual(fixed_cases(label)[name][:len(steps)], steps)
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
            verify_result("Bash", Step("fixed", hex_bytes=expected), result(raw), "linux")
        for raw in (b"63 61 66 c3 a9 0a", b"63 61 66 c3 a9 0a\n\n",
                    b"636166c3a90a\n", b"63 61 66 c3 a9 0d 0a\n",
                    b"63 61 66 c3 a9 zz\n", b"63 61 66 c3 a9 0a\n00\n",
                    b"prefix 63 61 66 c3 a9 0a\n"):
            with self.assertRaises(RuntimeError):
                verify_result("Bash", Step("fixed", hex_bytes=UTF8), result(raw), "linux")

    def test_bsd_hex_presentation(self):
        # Exact raw output observed in the failed macOS job, plus both
        # other fixed fixture byte sequences with BSD presentation.
        observed = b"           63  61  66  c3  a9  0a                                        \n\n"
        for label in ("Bash", "Zsh"):
            for raw, expected in (
                (observed, UTF8),
                (b"    ef  bb  bf  63  61  66  c3  a9  0a    \n\n", BOM),
                (b"    63  61  66  c3  a9  0d  0a    \n\n", CRLF),
            ):
                with self.subTest(label=label, raw=raw):
                    step = Step("fixed", hex_bytes=expected)
                    verify_result(label, step, result(raw), "darwin")
                    with self.assertRaisesRegex(RuntimeError, "hex evidence"):
                        verify_result(label, step, result(raw), "linux")
            for raw in (observed + b"\n", observed[:-1] + b" \n",
                        observed[:-1] + b"00\n", observed.replace(b"0a", b"0b"),
                        observed.replace(b"\n\n", b"\r\n\n"),
                        observed.replace(b"63", b"zz"), observed.rstrip(b"\n"),
                        b"\n" + observed, observed.replace(b"  61", b"\n61")):
                with self.subTest(label=label, raw=raw):
                    with self.assertRaisesRegex(RuntimeError, "hex evidence"):
                        verify_result(label, Step("fixed", hex_bytes=UTF8),
                                      result(raw), "darwin")

    def test_cmd_transport_preserves_fixed_quotes(self):
        prefix = [r"C:\Program Files\Fixed CMD\cmd.exe", "/d", "/c"]
        for group in fixed_cases("CMD").values():
            for step in group:
                with self.subTest(command=step.command):
                    expected = '"' + prefix[0] + '" /d /s /c "' + step.command + '"'
                    self.assertEqual(cmd_command_line(prefix, step), expected)
                    with patch("scripts.m02_smoke.subprocess.run", return_value=result()) as run:
                        invoke("CMD", prefix, step, Path("."))
                        args, kwargs = run.call_args
                        self.assertEqual(args, (expected,))
                        self.assertEqual(kwargs["executable"], prefix[0])
                        self.assertTrue(kwargs["capture_output"])
                        self.assertEqual(kwargs["stdin"], subprocess.DEVNULL)
                        self.assertNotIn("shell", kwargs)
                        self.assertNotIn("text", kwargs)
                    if '"' in step.command:
                        self.assertNotEqual(subprocess.list2cmdline([*prefix, step.command]),
                                            expected)
        for invalid in ([], [prefix[0], "/c"], [prefix[0], "/d", "/k"],
                        ['bad"exe', "/d", "/c"], ["bad\nexe", "/d", "/c"]):
            with self.assertRaisesRegex(ValueError, "prefix"):
                cmd_command_line(invalid, fixed_cases("CMD")["streams"][0])
        with patch("scripts.m02_smoke.subprocess.run") as run:
            with self.assertRaisesRegex(ValueError, "fixed M02 CMD step"):
                invoke("CMD", prefix, Step("echo not a fixed step"), Path("."))
            run.assert_not_called()

    def test_native_cmd_quoted_commands(self):
        if sys.platform != "win32":
            print("M02 native CMD quotation regression: not applicable on this runner")
            return
        executable = shutil.which("cmd.exe")
        self.assertIsNotNone(executable, "required native CMD missing")
        prefix = [str(Path(executable).resolve(strict=True)), "/d", "/c"]
        groups = original_cases("CMD")
        # Exercise the original failure, literal/regex and no-match
        # cases, both quoted FOR /F forms, FIND count and quoted pipes.
        steps = (groups["streams"][0], *groups["pipelines"],
                 groups["read-text"][1], *groups["filter-text"],
                 groups["transform-text"][1], groups["transform-text"][2])
        with tempfile.TemporaryDirectory(prefix="m02-native-cmd-") as folder:
            root = Path(folder).resolve(strict=True)
            expected = prepare(root, "CMD")
            for step in steps:
                with self.subTest(command=step.command):
                    require_state(root, expected)
                    verify_result("CMD", step, invoke("CMD", prefix, step, root))
                    require_state(root, expected)
        print("M02 native CMD quotation regression: nine fixed subprocess controls")

    def test_discriminating_filter_oracle(self):
        records = ("beta", "alpha", "beta", "gamma", "Beta", "betamax",
                   "prebeta", "a.*", "aZ", "za", "betabeta", "Alpha", "a.*")
        self.assertEqual(CONTRAST, records)
        predicates = (lambda x: x == "beta", lambda x: "beta" in x,
                      lambda x: x.casefold() == "beta", lambda x: x == "a.*",
                      lambda x: re.fullmatch(r"a.*", x) is not None,
                      lambda x: x == "bet", lambda x: re.search(r"a.*", x) is not None,
                      lambda x: "bet" in x)
        outputs = [tuple(x for x in records if p(x)) for p in predicates]
        for label in LABELS:
            extra = contrast_cases(label)
            steps = extra["filter-text"]
            for i, step in enumerate(steps):
                with self.subTest(label=label, index=i):
                    self.assertEqual(step.stdout, outputs[i])
                    code = 1 if not outputs[i] and label in ("Bash", "Zsh", "CMD") else 0
                    self.assertEqual(step.code, code)
                    self.assertEqual(step.stderr, ())
            self.assertEqual(extra["pipelines"][0].stdout, outputs[0])
            count = len(outputs[1] if label == "CMD" else outputs[0])
            self.assertEqual(extra["transform-text"][0].stdout, (str(count),))
            for intended, mutant in ((0, 1), (0, 2), (3, 4), (4, 6), (5, 7)):
                bad = steps[mutant]
                raw = b"".join(x.encode("ascii") + b"\n" for x in outputs[mutant])
                with self.assertRaises(RuntimeError):
                    verify_result(label, steps[intended], result(raw, code=bad.code))

    def test_hard_link_source_rejected_before_execution(self):
        with tempfile.TemporaryDirectory() as folder:
            top = Path(folder).resolve()
            root = top / "lab"
            root.mkdir()
            expected = prepare(root, "Bash")
            outside = top / "outside.txt"
            original = expected["records.txt"][1]
            outside.write_bytes(original)
            target = root / "records.txt"
            target.unlink()
            os.link(outside, target)
            self.assertGreater(target.lstat().st_nlink, 1)
            with patch("scripts.m02_smoke.invoke") as call:
                with self.assertRaisesRegex(RuntimeError, "hard link"):
                    verify_case("Bash", [], "streams", root)
                call.assert_not_called()
            self.assertEqual(outside.read_bytes(), original)

    def test_native_redirection_hard_link_substitution(self):
        # Real shell first write, real same-content hard link, then fail
        # closed at either postflight or the next preflight. No races.
        for label, smoke, _ in cases(sys.platform):
            exe = shutil.which(smoke[0])
            self.assertIsNotNone(exe)
            prefix = [str(Path(exe).resolve(strict=True)), *smoke[1:-1]]
            for boundary in ("none", "postflight", "preflight"):
                with self.subTest(label=label, boundary=boundary):
                    with tempfile.TemporaryDirectory() as folder:
                        top = Path(folder).resolve()
                        root = top / "lab"
                        root.mkdir()
                        prepare(root, label)
                        outside = top / "outside.txt"
                        data = redirected_bytes(label, "alpha")
                        outside.write_bytes(data)
                        target = root / "out.txt"
                        calls = []
                        checks = []

                        def substitute():
                            self.assertEqual(target.read_bytes(), data)
                            target.unlink()
                            os.link(outside, target)
                            self.assertGreater(target.lstat().st_nlink, 1)
                            self.assertEqual(outside.read_bytes(), data)

                        def observed(shell, argv, step, lab):
                            self.assertEqual(outside.read_bytes(), data)
                            outcome = invoke(shell, argv, step, lab)
                            calls.append(step.command)
                            self.assertEqual(outside.read_bytes(), data)
                            if len(calls) == 1 and boundary == "postflight":
                                substitute()
                            return outcome

                        def checked(lab, expected):
                            checks.append(1)
                            self.assertEqual(outside.read_bytes(), data)
                            if len(checks) == 3 and boundary == "preflight":
                                substitute()
                            try:
                                require_state(lab, expected)
                            finally:
                                self.assertEqual(outside.read_bytes(), data)

                        with patch("scripts.m02_smoke.invoke", side_effect=observed), \
                             patch("scripts.m02_smoke.require_state", side_effect=checked):
                            if boundary == "none":
                                verify_case(label, prefix, "redirection", root)
                                self.assertEqual(len(calls), 4)
                                self.assertEqual(len(checks), 8)
                            else:
                                with self.assertRaisesRegex(RuntimeError, "hard link"):
                                    verify_case(label, prefix, "redirection", root)
                                self.assertEqual(len(calls), 1)
                                self.assertEqual(len(checks), 2 if boundary == "postflight" else 3)
                        self.assertEqual(outside.read_bytes(), data)
                        print(f"M02 {label} hard-link regression {boundary}: PASS")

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
