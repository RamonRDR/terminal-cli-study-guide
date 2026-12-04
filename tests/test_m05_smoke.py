"""Discriminating synthetic M05 regressions, never native coverage credit."""
from contextlib import contextmanager, nullcontext, redirect_stdout
import io
import json
import os
from pathlib import Path
import re
import subprocess
import unittest
from unittest.mock import patch

from scripts import m05_smoke as m
from scripts.shell_smoke import cases
from scripts.validate import ROOT, required_groups


def result(status, stdout=b"", stderr=b""):
    return subprocess.CompletedProcess([], status, stdout, stderr)


class ScriptingTests(unittest.TestCase):
    def test_fixed_matrix_and_transport(self):
        slots = [(label, scenario)
                 for platform in ("linux", "darwin", "win32")
                 for label, _, _ in cases(platform)
                 for scenario in m.SCENARIOS]
        self.assertEqual(len(slots), 30)
        for platform, count in (("linux", 5), ("darwin", 10), ("win32", 15)):
            self.assertEqual(len(cases(platform)) * len(m.SCENARIOS), count)
        executable = Path("trusted")
        for label in m.LABELS:
            with self.subTest(label=label):
                name, content = m.script_spec(label, "S5")
                self.assertTrue(content.isascii())
                argv = m.fixed_argv(label, executable, "S5", ("demo report",))
                self.assertEqual(argv[-1], "demo report")
                self.assertTrue(argv[-2].endswith(name))
                if label == "CMD":
                    self.assertEqual(argv[1:6], ["/d", "/e:on", "/v:off", "/s", "/c"])
                    self.assertNotIn(b"\n", content.replace(b"\r\n", b""))
                elif label in m.PS:
                    self.assertEqual(argv[1:4], ["-NoProfile", "-NonInteractive", "-File"])
                    self.assertNotIn("-ExecutionPolicy", argv)
                for scenario, inputs in (("S1", ("demo & unexpected",)),
                                         ("S4", ("other",)), ("S5", ("demo",)),
                                         ("S2", ("anything",)), ("S6", ())):
                    with self.assertRaises(m.GuardError):
                        m.fixed_argv(label, executable, scenario, inputs)
                if label not in m.PS:
                    with self.assertRaises(m.GuardError):
                        m.fixed_argv(label, executable, "S3", ("native",))
        with self.assertRaises(m.GuardError):
            m.script_spec("unknown", "S1")

    def test_exact_status_and_both_streams(self):
        m.verify_streams("Bash", result(7, stderr=b"event=failed category=demo\n"),
                         7, stderr=("event=failed category=demo",))
        m.verify_streams("CMD", result(0, b"ready\r\n", b"event=completed category=demo\r\n"),
                         0, ("ready",), ("event=completed category=demo",))
        for bad in (result(0, stderr=b"event=failed category=demo\n"),
                    result(7, b"unexpected\n", b"event=failed category=demo\n"),
                    result(7, stderr=b"event=failed category=demo\nextra\n"),
                    result(7, stderr=b"event=failed category=demo"),
                    result(7, stderr=b"event=failed category=demo\r\n")):
            with self.assertRaises(m.GuardError):
                m.verify_streams("Bash", bad, 7, stderr=("event=failed category=demo",))
        with self.assertRaises(m.GuardError):
            m.verify_streams("CMD", result(0, b"process\r\nskip\n"), 0, ("process", "skip"))

    def test_s4_real_fixture_with_synthetic_child(self):
        # The native implementation is exercised only in the CI smoke step.
        with m.laboratory() as lab:
            before = set(lab.files)
            observations = []
            def child(argv, cwd, env):
                path = cwd / m.TARGET
                observations.append((argv[-1], path.exists()))
                if path.exists():
                    return result(0, b"unchanged\n")
                if argv[-1] == "dry":
                    return result(0, b"would-create\n")
                m.exclusive(path, b"ready\n")
                return result(0, b"created\n")
            with patch.object(m, "environment", return_value={}), \
                 patch.object(m, "bounded", side_effect=child), redirect_stdout(io.StringIO()):
                m.run_case(lab, "Bash", Path("trusted"), "S4")
            self.assertEqual(observations, [("dry", False), ("apply", False),
                                            ("apply", True), ("dry", True)])
            self.assertEqual(set(lab.files), before | {"s4.sh", m.TARGET})
            self.assertEqual((lab.work / m.TARGET).read_bytes(), b"ready\n")
            lab.check()

    def test_s4_rejects_conflict_unknown_and_mutation(self):
        with m.laboratory() as lab:
            m.materialize(lab, "Bash", "S4")
            path = lab.add(m.TARGET, b"conflicting")
            with patch.object(m, "bounded") as launch:
                with self.assertRaises(m.GuardError):
                    m.invoke(lab, "Bash", Path("trusted"), "S4", ("apply",))
                launch.assert_not_called()
            self.assertEqual(path.read_bytes(), b"conflicting")
        with m.laboratory() as lab:
            script = m.materialize(lab, "Bash", "S4")
            unknown = lab.work / m.TARGET
            unknown.mkdir()
            try:
                with patch.object(m, "bounded") as launch, redirect_stdout(io.StringIO()):
                    with self.assertRaises(m.GuardError):
                        m.invoke(lab, "Bash", Path("trusted"), "S4", ("dry",))
                    launch.assert_not_called()
            finally:
                unknown.rmdir()
            def mutate(argv, cwd, env):
                info = script.stat()
                os.utime(script, ns=(info.st_atime_ns, info.st_mtime_ns - 2_000_000_000))
                return result(0, b"would-create\n")
            with patch.object(m, "environment", return_value={}), \
                 patch.object(m, "bounded", side_effect=mutate):
                with self.assertRaises(m.GuardError):
                    m.invoke(lab, "Bash", Path("trusted"), "S4", ("dry",))

    def test_required_gate_and_cleanup(self):
        matrix = cases("win32")
        with patch.object(m, "cases", return_value=matrix), \
             patch.object(m, "shell_runtime", return_value=Path("trusted")), \
             patch.object(m, "version_probe"), \
             patch.object(m, "laboratory", side_effect=lambda: nullcontext(object())), \
             patch.object(m, "run_case") as native, redirect_stdout(io.StringIO()) as report:
            self.assertTrue(m.run())
        self.assertEqual(native.call_count, 15)
        self.assertIn("planned=15; required_native=15; verified=15; failed_or_hold=0",
                      report.getvalue())
        self.assertEqual(report.getvalue().count(": VERIFIED"), 15)
        def fail(lab, label, executable, scenario):
            if label == "CMD" and scenario == "S4":
                raise m.GuardError("guard")
        with patch.object(m, "cases", return_value=matrix), \
             patch.object(m, "shell_runtime", return_value=Path("trusted")), \
             patch.object(m, "version_probe"), \
             patch.object(m, "laboratory", side_effect=lambda: nullcontext(object())), \
             patch.object(m, "run_case", side_effect=fail), redirect_stdout(io.StringIO()) as report:
            self.assertFalse(m.run())
        self.assertIn("verified=14; failed_or_hold=1", report.getvalue())
        with patch.object(m, "cases", return_value=matrix), \
             patch.object(m, "shell_runtime", side_effect=RuntimeError("unavailable")), \
             patch.object(m, "run_case") as native, redirect_stdout(io.StringIO()) as report:
            self.assertFalse(m.run())
            native.assert_not_called()
        self.assertIn("verified=0; failed_or_hold=15", report.getvalue())
        @contextmanager
        def failed_cleanup():
            yield object()
            raise m.GuardError("unconfirmed cleanup")
        with patch.object(m, "cases", return_value=matrix), \
             patch.object(m, "shell_runtime", return_value=Path("trusted")), \
             patch.object(m, "version_probe"), \
             patch.object(m, "laboratory", side_effect=failed_cleanup), \
             patch.object(m, "run_case"), redirect_stdout(io.StringIO()) as report:
            self.assertFalse(m.run())
        self.assertIn("verified=0; failed_or_hold=15", report.getvalue())
        self.assertNotIn(": VERIFIED", report.getvalue())

    def test_documentary_contract_and_code_parity(self):
        specs = ["docs/specs/shell-scripting-automation/README" + s + ".md"
                 for s in ("", ".pt-BR", ".es")]
        self.assertIn(specs, list(required_groups()))
        data = json.loads((ROOT / "curriculum/manifest.json").read_text(encoding="utf-8"))
        module = next(x for x in data["modules"] if x["id"] == "M05")
        self.assertEqual(len(module["entries"]), 10)
        for entry in module["entries"]:
            self.assertEqual(entry["status"], "published")
            blocks = []
            for loc in ("en", "pt-BR", "es"):
                body = (ROOT / entry["localizedPaths"][loc]).read_text(encoding="utf-8")
                self.assertEqual(len(re.findall(r"^## ", body, re.M)), 10)
                self.assertIn("docs/specs/shell-scripting-automation/README", body)
                blocks.append(re.findall(r"^"+r"\x60{3}[^\n]*\n([\s\S]*?)^\x60{3}$", body, re.M))
            self.assertEqual(blocks[0], blocks[1])
            self.assertEqual(blocks[0], blocks[2])
            self.assertEqual(len(blocks[0]), 0 if entry["id"] == "m05.scheduling" else 3)


if __name__ == "__main__":
    unittest.main()
