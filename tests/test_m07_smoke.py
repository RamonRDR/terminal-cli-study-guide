"""Synthetic M07 oracle/guard regressions; no native project credit."""
import contextlib
import io
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

from scripts.shell_smoke import cases
from scripts.m04_smoke import GuardError
from scripts import m07_smoke as m


def result(status, out=b"", err=b""):
    return subprocess.CompletedProcess([], status, out, err)


class M07Tests(unittest.TestCase):
    def test_matrix_and_fixed_scripts(self):
        counts = []
        invocations = []
        for platform in ("linux", "darwin", "win32"):
            matrix = [m.required_projects(platform, label) for label, _, _ in cases(platform)]
            counts.append(sum(len(group) for group in matrix))
            invocations.append(sum(len(m.PHASES[p]) for group in matrix for p in group))
        self.assertEqual(counts, [8, 12, 20])
        self.assertEqual(invocations, [34, 51, 85])
        for label in m.LABELS:
            for project in m.PROJECTS:
                name, body = m.script_spec(label, project)
                self.assertTrue(name.startswith("m07-p"))
                self.assertTrue(body.decode("ascii"))
                for phase in m.PHASES[project]:
                    argv = m.argv_for(label, Path("/fixed-shell"), project, phase)
                    self.assertEqual(argv[0], str(Path("/fixed-shell")))
                if project == "P06":
                    self.assertNotIn(b"python", body.lower())
                    self.assertEqual(m.argv_for(label, Path("/fixed-shell"), project, "bad")[-1], "bad")
        with self.assertRaises(GuardError):
            m.argv_for("Bash", Path("/fixed-shell"), "P08", "arbitrary")
        with self.assertRaises(GuardError):
            m.script_spec("unknown", "P01")

    def test_log_and_order_oracles(self):
        for label in ("Bash", "CMD"):
            for phase, expected in (("good", (0, ("INFO=2", "WARN=1", "ERROR=1"))),
                                    ("syntax", (2, ("syntax",))),
                                    ("blank", (2, ("syntax",))),
                                    ("semantic", (2, ("semantic",)))):
                self.assertEqual(m.log_oracle(m.fixtures("P04", phase, label)["events.log"]), expected)
            for phase, expected in (("publish", 5), ("syntax", None),
                                    ("duplicate", None), ("semantic", 6)):
                self.assertEqual(m.order_oracle(m.fixtures("P08", phase, label)["orders.txt"]), expected)
        self.assertEqual(m.log_oracle(b"INFO|error_error\n")[0], 2)
        self.assertEqual(m.log_oracle(b"INFO|a|b\n"), (2, ("syntax",)))
        self.assertIsNone(m.order_oracle(b"A|2\nB|3\n\n"))
        with self.assertRaises(GuardError):
            m.order_oracle(b"A|2\nB|3")

    def test_workspace_guard_and_no_fabricated_creation(self):
        with m.project_lab("P01", {}) as (lab, tree):
            before = tree.expect({})
            with self.assertRaises(GuardError):
                m.verify_phase("Bash", "P01", "create", tree, {}, before,
                               result(0, b"created\n"), "")
            # Synthetic fixture mutation only, not an executed shell scenario.
            path = tree.root / "output"
            path.write_bytes(b"KEEP")
            try:
                with self.assertRaises(GuardError):
                    tree.snapshot()
            finally:
                path.unlink()
            self.assertEqual(lab.sentinel.read_bytes(), b"external fictional sentinel\n")
            tree.expect({})
        self.assertFalse(lab.outer.exists())

    def test_inventory_and_binary_contrast(self):
        expected = m.inventory_tree()
        with m.project_lab("P02", expected) as (_, tree):
            before = tree.expect(expected)
            good = result(0, b"data/a.txt|1\ndata/demo report.txt|3\ncount=2\n")
            m.verify_phase("Bash", "P02", "good", tree, expected, before, good, "")
            with self.assertRaises(GuardError):
                m.verify_phase("Bash", "P02", "good", tree, expected, before,
                               result(0, b"data/a.txt|2\ndata/demo report.txt|3\ncount=2\n"), "")
        corrupt = m.fixtures("P05", "corrupt", "Bash")
        self.assertEqual(len(corrupt["backup/a.txt"]), len(corrupt["source/a.txt"]))
        self.assertNotEqual(corrupt["backup/a.txt"], corrupt["source/a.txt"])
        with m.project_lab("P05", corrupt) as (_, tree):
            before = tree.expect(corrupt)
            m.verify_phase("Bash", "P05", "corrupt", tree, corrupt, before, result(2), "")
            with self.assertRaises(GuardError):
                m.verify_phase("Bash", "P05", "corrupt", tree, corrupt, before,
                               result(0, b"verified\n"), "")

    def test_cmd_inventory_rejects_false_success_and_bad_report(self):
        # Synthetic child results: the existing five native phases are still
        # required; this test independently checks their exact output/status.
        for phase in m.PHASES["P02"]:
            inputs = m.fixtures("P02", phase, "CMD")
            valid = phase in ("good", "repeat")
            with self.subTest(phase=phase), m.project_lab("P02", inputs) as (_, tree):
                before = tree.expect(inputs)
                for ending in (b"\n", b"\r\n"):
                    report = ending.join((b"data/a.txt|1", b"data/demo report.txt|3",
                                          b"count=2")) + ending
                    expected = result(0, report) if valid else result(2)
                    self.assertEqual(m.verify_phase("CMD", "P02", phase, tree,
                                                   inputs, before, expected, ""), inputs)
                    wrong = (result(2), result(0), result(0, report.replace(b"|1", b"|2")),
                             result(0, report, b"unexpected" + ending)) if valid else (
                                 result(0), result(0, report), result(2, report),
                                 result(2, err=b"unexpected" + ending))
                    for observed in wrong:
                        with self.assertRaises(GuardError):
                            m.verify_phase("CMD", "P02", phase, tree, inputs,
                                           before, observed, "")

    def test_env_and_application_streams(self):
        good = b"M07_MODE=demo\nM07_REGION=ABSENT\n"
        m.check_env("Bash", result(0, good), False)
        m.check_env("Bash", result(2, err=b"missing-mode\n"), True)
        for bad in (result(0, good + b"M07_PRIVATE\n"),
                    result(0, good, b"DO-NOT-REPORT\n"),
                    result(0, b"M07_MODE=demo\n"), result(7, good)):
            with self.assertRaises(GuardError):
                m.check_env("Bash", bad, False)
        with m.project_lab("P06", {}) as (_, tree):
            before = tree.expect({})
            m.verify_phase("Bash", "P06", "bad", tree, {}, before,
                           result(7, err=b"error=invalid-input\n"), "")
            with self.assertRaises(GuardError):
                m.verify_phase("Bash", "P06", "bad", tree, {}, before,
                               result(0, err=b"error=invalid-input\n"), "")

    def test_p06_negative_shell_contract_all_labels(self):
        # Synthetic CompletedProcess results; no shell launch or native credit.
        for label in m.LABELS:
            endings = (b"\n",) if label in m.POSIX else (b"\n", b"\r\n")
            for ending in endings:
                with self.subTest(label=label, ending=ending):
                    with m.project_lab("P06", {}) as (_, tree):
                        before = tree.expect({})
                        error = b"error=invalid-input" + ending
                        self.assertEqual(m.verify_phase(label, "P06", "bad", tree,
                                                       {}, before, result(7, err=error), ""), {})
                        for invalid in (result(0, err=error), result(7),
                                        result(7, err=b"wrong" + ending),
                                        result(7, out=error),
                                        result(7, b"result=DEMO" + ending, error)):
                            with self.assertRaises(GuardError):
                                m.verify_phase(label, "P06", "bad", tree,
                                               {}, before, invalid, "")

    def test_p06_python_supplement_negative_contract(self):
        # Keep the real stream oracle and laboratory; only mock child results.
        good = result(0, b"result=DEMO\n")
        bad = result(7, err=b"error=invalid-input\n")
        version = result(0, b"Python 3.12.8\n")

        def responses(negative):
            return [version] + [negative if phase == "bad" else good
                                for phase in m.PHASES["P06"]]

        with patch.object(m, "bounded", side_effect=responses(bad)) as launch, \
                contextlib.redirect_stdout(io.StringIO()) as log:
            m.python_supplement()
        self.assertEqual(launch.call_count, 4)
        argv = [call.args[0][1:] for call in launch.call_args_list]
        self.assertEqual(argv[0], ["-I", "-B", "--version"])
        self.assertEqual(argv[1:], [
            ["-I", "-B", "m07-app.py", "bad" if phase == "bad" else "demo"]
            for phase in m.PHASES["P06"]])
        self.assertIn("M07 supplemental project=P06 phase=bad status=7", log.getvalue())
        self.assertIn("M07 supplemental P06 Python: VERIFIED", log.getvalue())

        for invalid in (result(0, err=bad.stderr), result(7),
                        result(7, err=b"wrong\n"), result(7, out=bad.stderr),
                        result(7, good.stdout, bad.stderr)):
            with self.subTest(status=invalid.returncode, stdout=invalid.stdout,
                              stderr=invalid.stderr):
                with patch.object(m, "bounded", side_effect=responses(invalid)), \
                        contextlib.redirect_stdout(io.StringIO()) as log:
                    with self.assertRaises(GuardError):
                        m.python_supplement()
                self.assertNotIn("M07 supplemental P06 Python: VERIFIED", log.getvalue())

    def test_pipeline_failure_preserves_result_and_no_stage(self):
        inputs = m.fixtures("P08", "fail-prior", "Bash")
        failed = result(7, b"total=5\n", b"injected\n")
        with m.project_lab("P08", inputs) as (_, tree):
            before = tree.expect(inputs)
            m.verify_phase("Bash", "P08", "fail-prior", tree, inputs, before, failed, "")
            stage = tree.root / "stage.txt"
            stage.write_bytes(m.TOTAL)
            try:
                with self.assertRaises(GuardError):
                    m.verify_phase("Bash", "P08", "fail-prior", tree, inputs, before, failed, "")
            finally:
                stage.unlink()
            (tree.root / "result.txt").write_bytes(b"total=6\n")
            with self.assertRaises(GuardError):
                m.verify_phase("Bash", "P08", "fail-prior", tree, inputs, before, failed, "")

    def test_required_gate_and_separate_supplement(self):
        matrix = cases(sys.platform)
        count = sum(len(m.required_projects(sys.platform, label)) for label, _, _ in matrix)
        with patch.object(m, "shell_runtime", return_value=Path("/fixed-shell")), \
                patch.object(m, "version_probe", return_value="1.2.3"), \
                patch.object(m, "run_case") as run_case, \
                patch.object(m, "python_supplement") as supplement, \
                contextlib.redirect_stdout(io.StringIO()) as log:
            self.assertTrue(m.run())
            self.assertEqual(run_case.call_count, count)
            self.assertEqual(supplement.call_count, 1)
            self.assertIn(f"verified={count}; failed_or_hold=0; supplemental_python=1/1", log.getvalue())
            supplement.side_effect = GuardError("synthetic failure")
            self.assertFalse(m.run())
            supplement.side_effect = None
            run_case.side_effect = GuardError("synthetic native failure")
            self.assertFalse(m.run())


if __name__ == "__main__":
    unittest.main()
