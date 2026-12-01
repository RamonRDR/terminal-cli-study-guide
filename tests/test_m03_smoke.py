"""Regression controls for M03 fixed environment isolation."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from scripts.m03_smoke import (CASE_NAMES, LABELS, Step, child_environment, fixed_cases,
                                fixture, invoke, prepare, require_state, run_group, verify_result)


def result(stdout=b"", stderr=b"", code=0):
    return SimpleNamespace(stdout=stdout, stderr=stderr, returncode=code)


class EnvironmentTests(unittest.TestCase):
    def test_fixed_inventory(self):
        for label in LABELS:
            groups = fixed_cases(label)
            self.assertEqual(tuple(groups), CASE_NAMES)
            self.assertEqual([len(steps) for steps in groups.values()], [2] * 7)
        with self.assertRaises(ValueError):
            fixed_cases("unsupported")

    def test_allowlist_no_host_secrets(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root, "Bash")
            step = fixed_cases("Bash")["environment"][0]
            with patch("scripts.m03_smoke.os.environ", {"M03_FAKE_SECRET": "fictional-secret", "BASH_ENV": "fictional-profile",
                                         "ENV": "fictional-profile", "M03_SHARED": "bad"}):
                env = child_environment(root, "Bash", "/bin/bash", step)
                self.assertNotIn("M03_FAKE_SECRET", env)
                self.assertNotIn("BASH_ENV", env)
                self.assertNotIn("ENV", env)
                self.assertNotIn("M03_SHARED", env)
                self.assertEqual(env["M03_VALUE"], "fictional")
                self.assertEqual(env["HOME"], str(root / "home"))
                self.assertEqual(os.environ["M03_FAKE_SECRET"], "fictional-secret")

    def test_precedence_and_independent_markers(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root, "Bash")
            one, two = fixed_cases("Bash")["path-variable"]
            a = child_environment(root, "Bash", "/bin/bash", one)
            b = child_environment(root, "Bash", "/bin/bash", two)
            self.assertEqual(a["PATH"], ":".join((str(root / "first"), str(root / "second"))))
            self.assertEqual(b["PATH"], ":".join((str(root / "second"), str(root / "first"))))
            for step in fixed_cases("Bash")["environment-diagnostics"]:
                self.assertEqual(child_environment(root, "Bash", "/bin/bash", step)["M03_SETTING"],
                                 step.records[0])
            self.assertNotIn("M03_SETTING", a)

    def test_nonfixed_step_and_prefix_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root, "Bash")
            fixed = fixed_cases("Bash")["environment"][0]
            with patch("scripts.m03_smoke.subprocess.run") as run:
                for invalid in (Step("echo arbitrary", ("arbitrary",)),
                                Step(fixed.command, fixed.records, ("M03_VALUE", "bad"))):
                    with self.assertRaises(ValueError):
                        invoke(root, "Bash", "/bin/bash", ("--noprofile", "--norc", "-c"), invalid)
                with self.assertRaises(ValueError):
                    invoke(root, "Bash", "/bin/bash", ("-c",), fixed)
                run.assert_not_called()

    def test_exact_result_oracle(self):
        step = Step("fixed", ("alpha", "beta"))
        for label in LABELS:
            verify_result(label, step, result(b"alpha\nbeta\n"))
            if label not in ("Bash", "Zsh"):
                verify_result(label, step, result(b"alpha\r\nbeta\r\n"))
            else:
                with self.assertRaises(RuntimeError):
                    verify_result(label, step, result(b"alpha\r\nbeta\r\n"))
            for bad in (result(b"beta\nalpha\n"), result(b"alpha\nbeta"),
                        result(b"alpha\nbeta\n\n"), result(b"alpha\r\nbeta\n"),
                        result(b"alpha\nbeta\n", b"err\n"), result(b"alpha\nbeta\n", code=1)):
                with self.assertRaises(RuntimeError):
                    verify_result(label, step, bad)

    def test_collision_before_execution(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root, "Bash")
            (root / "work" / "m03-probe").write_bytes(b"unexpected")
            with patch("scripts.m03_smoke.invoke") as run:
                with self.assertRaises(RuntimeError):
                    run_group(root, "Bash", "/bin/bash", (), "path-variable")
                run.assert_not_called()

    def test_same_content_hard_link_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            top = Path(folder).resolve()
            root = top / "lab"
            root.mkdir()
            prepare(root, "Bash")
            outside = top / "outside.txt"
            data = fixture("Bash")["work"]["history.txt"]
            outside.write_bytes(data)
            target = root / "work" / "history.txt"
            target.unlink()
            os.link(outside, target)
            with patch("scripts.m03_smoke.invoke") as run:
                with self.assertRaises(RuntimeError):
                    run_group(root, "Bash", "/bin/bash", (), "shell-history")
                run.assert_not_called()
            self.assertEqual(outside.read_bytes(), data)

    def test_mutation_stops_next_step(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root, "Bash")
            def change(*args):
                (root / "work" / "sentinel.txt").write_bytes(b"changed")
                return result(b"fictional\n")
            with patch("scripts.m03_smoke.invoke", side_effect=change) as run:
                with self.assertRaises(RuntimeError):
                    run_group(root, "Bash", "/bin/bash", (), "environment")
                self.assertEqual(run.call_count, 1)

    def test_prepare_requires_empty_root(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            (root / "existing").write_bytes(b"unchanged")
            with self.assertRaises(RuntimeError):
                prepare(root, "Bash")
            self.assertEqual((root / "existing").read_bytes(), b"unchanged")

    def test_subprocess_uses_explicit_environment(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root, "Bash")
            step = fixed_cases("Bash")["environment"][0]
            with patch("scripts.m03_smoke.subprocess.run", return_value=result(b"fictional\n")) as run:
                invoke(root, "Bash", "/bin/bash", ("--noprofile", "--norc", "-c"), step)
                args, kwargs = run.call_args
                self.assertEqual(args[0][0], "/bin/bash")
                self.assertEqual(kwargs["cwd"], root / "work")
                self.assertEqual(kwargs["env"]["M03_VALUE"], "fictional")
                self.assertNotIn("BASH_ENV", kwargs["env"])
                self.assertTrue(kwargs["capture_output"])
                self.assertEqual(kwargs["stdin"], subprocess.DEVNULL)
                self.assertNotIn("shell", kwargs)

    def test_windows_system_environment_and_transport(self):
        if sys.platform != "win32":
            return
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root, "CMD")
            base = os.environ.get("SystemRoot")
            exe = Path(base) / "System32" / "cmd.exe"
            step = fixed_cases("CMD")["shell-history"][1]
            with patch("scripts.m03_smoke.subprocess.run", return_value=result(b"echo done\r\n")) as run:
                invoke(root, "CMD", exe, ("/d", "/c"), step, base)
                args, kwargs = run.call_args
                self.assertEqual(args[0], '"' + str(exe) + '" /d /s /c "' + step.command + '"')
                self.assertEqual(kwargs["executable"], str(exe))
                self.assertEqual(kwargs["env"]["USERPROFILE"], str(root / "home"))
                self.assertEqual(kwargs["env"]["ComSpec"], str(exe))
                self.assertNotIn("PSModulePath", kwargs["env"])


if __name__ == "__main__":
    unittest.main()
