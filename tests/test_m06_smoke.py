"""Discriminating synthetic M06 tests; no native scenario credit."""
from contextlib import nullcontext, redirect_stdout
import io
import os
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

from scripts import m06_smoke as m
from scripts.shell_smoke import cases
from scripts.validate import required_groups


def result(status=0, stdout=b"", stderr=b""):
    return subprocess.CompletedProcess([], status, stdout, stderr)


class ProfessionalCLITests(unittest.TestCase):
    def test_fixed_matrix_and_transport(self):
        for platform, count in (("linux", 4), ("darwin", 8), ("win32", 12)):
            self.assertEqual(len(cases(platform)) * len(m.SCENARIOS), count)
        for label in m.LABELS:
            for scenario in m.SCENARIOS:
                for phase in m.PHASES[scenario]:
                    name, data = m.script_spec(label, scenario, phase)
                    self.assertTrue(data.isascii())
                    argv = m.fixed_argv(label, Path("trusted"), scenario, phase)
                    self.assertTrue(argv[-1].endswith(name))
                    if label == "CMD":
                        self.assertEqual(argv[1:6], ["/d", "/e:on", "/v:off", "/s", "/c"])
                        self.assertNotIn(b"\n", data.replace(b"\r\n", b""))
                    elif label in m.PS:
                        self.assertEqual(argv[1:4], ["-NoProfile", "-NonInteractive", "-File"])
                        self.assertNotIn("-ExecutionPolicy", argv)
            for scenario, phase in (("S5", "good"), ("S4", "demo & other"), ("S1", "ready")):
                with self.assertRaises(m.GuardError):
                    m.fixed_argv(label, Path("trusted"), scenario, phase)
        with self.assertRaises(m.GuardError):
            m.script_spec("unknown", "S1", "found")

    def test_path_and_status_oracles(self):
        with m.laboratory() as lab:
            line = os.fsencode(str(lab.work)) + b"\n"
            m.check_path("Bash", result(stdout=line), lab.work, directory=True)
            for bad in (result(1, line), result(stdout=line + line),
                        result(stdout=b"relative\n"), result(stdout=line, stderr=b"error")):
                with self.assertRaises(m.GuardError):
                    m.check_path("Bash", bad, lab.work, directory=True)
            with self.assertRaises(m.GuardError):
                m.check_path("Bash", result(stdout=line), lab.root, directory=True)
        m.verify_streams("CMD", result(1, b"absent\r\n"), 1, ("absent",))
        with self.assertRaises(m.GuardError):
            m.verify_streams("CMD", result(0, b"absent\r\n"), 1, ("absent",))

    def test_structured_oracle_distinguishes_transport_and_semantics(self):
        data = m.GOOD_JSON + m.GOOD_CSV
        m.semantic_oracle(m.check_data("Bash", result(stdout=data), m.GOOD_JSON, m.GOOD_CSV))
        ps = b"demo report\r\n2\r\ndemo, report\r\n2\r\n"
        m.semantic_oracle(m.check_data("PowerShell 7", result(stdout=ps), m.GOOD_JSON, m.GOOD_CSV))
        bad = m.check_data("CMD", result(stdout=m.BAD_JSON + m.BAD_CSV), m.BAD_JSON, m.BAD_CSV)
        self.assertEqual(bad, m.CONTRAST)
        with self.assertRaises(m.GuardError):
            m.semantic_oracle(bad)
        for j, c in ((b'{"name":"demo report"}\n', m.GOOD_CSV),
                     (b'{"name":"demo report","count":true}\n', m.GOOD_CSV),
                     (b'{"name":"x","name":"y","count":2}\n', m.GOOD_CSV),
                     (b'{', m.GOOD_CSV),
                     (m.GOOD_JSON, b'name,count\n"demo, report",2,extra\n')):
            with self.assertRaises(m.GuardError):
                m.parse_records(j, c)
        for wrong in (result(stdout=data + b"extra\n"), result(1, data),
                      result(stdout=data, stderr=b"error")):
            with self.assertRaises(m.GuardError):
                m.check_data("Bash", wrong, m.GOOD_JSON, m.GOOD_CSV)
        with self.assertRaises(m.GuardError):
            m.check_data("PowerShell 7", result(stdout=data), m.GOOD_JSON, m.GOOD_CSV)

    def test_repeat_and_mutation_guards(self):
        with m.laboratory() as lab:
            observed = []
            def child(argv, cwd, env):
                observed.append(argv[-1])
                data = (m.BAD_JSON + m.BAD_CSV if argv[-1].endswith("bad.sh")
                        else m.GOOD_JSON + m.GOOD_CSV)
                return result(stdout=data)
            with patch.object(m, "environment", return_value={}), \
                 patch.object(m, "verified_executable"), patch.object(m, "bounded", side_effect=child), \
                 redirect_stdout(io.StringIO()):
                m.run_case(lab, "Bash", Path("trusted"), "S4")
            self.assertEqual(observed, ["./s4-good.sh", "./s4-good.sh", "./s4-bad.sh"])
            self.assertEqual((lab.work / "demo.json").read_bytes(), m.GOOD_JSON)
            script = lab.work / "s4-good.sh"
            def mutate(argv, cwd, env):
                info = script.stat()
                os.utime(script, ns=(info.st_atime_ns, info.st_mtime_ns - 2_000_000_000))
                return result(stdout=m.GOOD_JSON + m.GOOD_CSV)
            with patch.object(m, "environment", return_value={}), \
                 patch.object(m, "verified_executable"), patch.object(m, "bounded", side_effect=mutate):
                with self.assertRaises(m.GuardError):
                    m.invoke(lab, "Bash", Path("trusted"), "S4", "good")

    def test_lifecycle_rejects_false_readiness(self):
        # Synthetic worker and shell output: no child is actually started.
        from unittest.mock import MagicMock
        with m.laboratory() as lab:
            worker = MagicMock()
            worker.__enter__.return_value = worker
            worker.nonce = "a" * 32
            worker.process.returncode = 0
            with patch.object(m, "environment", return_value={}), \
                 patch.object(m, "Worker", return_value=worker), \
                 patch.object(m, "invoke", side_effect=[result(2, b"not-ready\n"),
                                                         result(stdout=b"wrong")]):
                with self.assertRaises(m.GuardError):
                    m.run_case(lab, "Bash", Path("trusted"), "S3")
            worker.finish.assert_not_called()
            worker.__exit__.assert_called_once()

    def test_required_gate_and_locale_group(self):
        matrix = cases("win32")
        with patch.object(m, "cases", return_value=matrix), \
             patch.object(m, "shell_runtime", return_value=Path("trusted")), \
             patch.object(m, "version_probe"), \
             patch.object(m, "laboratory", side_effect=lambda: nullcontext(object())), \
             patch.object(m, "run_case") as native, redirect_stdout(io.StringIO()) as report:
            self.assertTrue(m.run())
        self.assertEqual(native.call_count, 12)
        self.assertIn("planned=12; required_native=12; verified=12; failed_or_hold=0", report.getvalue())
        with patch.object(m, "cases", return_value=matrix), \
             patch.object(m, "shell_runtime", return_value=Path("trusted")), \
             patch.object(m, "version_probe", side_effect=m.GuardError("probe")), \
             patch.object(m, "run_case") as native, redirect_stdout(io.StringIO()) as report:
            self.assertFalse(m.run())
        native.assert_not_called()
        self.assertIn("failed_or_hold=12", report.getvalue())
        def fail_case(lab, label, executable, scenario):
            if label == "CMD" and scenario == "S3":
                raise m.GuardError("cleanup")
        with patch.object(m, "cases", return_value=matrix), \
             patch.object(m, "shell_runtime", return_value=Path("trusted")), \
             patch.object(m, "version_probe"), \
             patch.object(m, "laboratory", side_effect=lambda: nullcontext(object())), \
             patch.object(m, "run_case", side_effect=fail_case), redirect_stdout(io.StringIO()) as report:
            self.assertFalse(m.run())
        self.assertIn("verified=11; failed_or_hold=1", report.getvalue())
        self.assertIn(["docs/specs/developer-tools-professional-cli/README.md",
                       "docs/specs/developer-tools-professional-cli/README.pt-BR.md",
                       "docs/specs/developer-tools-professional-cli/README.es.md"],
                      list(required_groups()))


if __name__ == "__main__":
    unittest.main()
