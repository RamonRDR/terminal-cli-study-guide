"""M04 safety controls; native evidence is separate from synthetic subcases."""
import base64
from contextlib import redirect_stdout
import io
import os
from pathlib import Path
import re
import socket
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from scripts import m04_smoke as m
from scripts.shell_smoke import cases
from scripts.validate import ROOT, required_groups


class ProcessPermissionTests(unittest.TestCase):
    def test_fixed_inventory_and_transport(self):
        planned = m.planned_cases()
        self.assertEqual(len(planned), 18)
        self.assertEqual(len(set(planned)), 18)
        self.assertEqual(sum(len(m.planned_cases()) * len(cases(p))
                             for p in ("linux", "win32", "darwin")), 108)
        for label in m.LABELS:
            table = m.command_table(label)
            self.assertIn("inspect", table)
            self.assertNotIn("arbitrary", table)
            self.assertFalse(any("taskkill" in text.lower() for text in table.values()))
        self.assertNotIn("terminate", m.command_table("CMD"))
        self.assertIn("HOLD", m.HOLD_CMD)
        with self.assertRaises(ValueError):
            m.command_table("unknown")

    def test_exclusive_fixture_inventory_and_bytes(self):
        with m.laboratory() as lab:
            lab.check()
            with self.assertRaises(RuntimeError):
                lab.add("note.txt", b"replacement")
            with self.assertRaises(RuntimeError):
                lab.add("../escape.txt", b"x")
            extra = lab.work / "extra.txt"
            extra.write_bytes(b"x")
            try:
                with self.assertRaises(RuntimeError):
                    lab.check()
            finally:
                extra.unlink()
            note = lab.work / "note.txt"
            note.write_bytes(b"wrong")
            try:
                with self.assertRaises(RuntimeError):
                    lab.check()
            finally:
                note.write_bytes(m.NOTE)

    def test_reparse_or_nonregular_rejected(self):
        with m.laboratory() as lab:
            p = lab.work / "unexpected.txt"
            p.mkdir()
            try:
                with self.assertRaises(RuntimeError):
                    lab.check(("unexpected.txt",))
            finally:
                p.rmdir()
            # Windows symbolic link creation may need extra privilege;
            # native hardlink is a separate mandatory test. Model the
            # metadata rejection without requesting elevation.
            if os.name != "nt":
                for target in (lab.sentinel, lab.outer / "absent.txt"):
                    p.symlink_to(target)
                    try:
                        with self.assertRaises(RuntimeError):
                            lab.check(("unexpected.txt",))
                    finally:
                        p.unlink()
            from types import SimpleNamespace
            import stat
            fake = SimpleNamespace(st_mode=stat.S_IFREG | 0o600, st_nlink=1,
                                   st_file_attributes=0x400)
            with patch.object(Path, "lstat", return_value=fake), \
                 patch.object(Path, "is_symlink", return_value=False), \
                 patch.object(Path, "is_junction", return_value=False, create=True):
                with self.assertRaises(RuntimeError):
                    m.plain(p)

    def test_hardlink_external_sentinel(self):
        with m.laboratory() as lab:
            path = lab.add("probe.txt", m.SENTINEL)
            backup = lab.work / "original.txt"
            path.rename(backup)
            os.link(lab.sentinel, path)
            try:
                with self.assertRaises(RuntimeError):
                    lab.check(("original.txt",))
                self.assertEqual(lab.sentinel.read_bytes(), m.SENTINEL)
            finally:
                path.unlink()
                backup.rename(path)
            lab.check()

    def test_same_bytes_replacement_rejected(self):
        with m.laboratory() as lab:
            path = lab.work / "note.txt"
            backup = lab.work / "original.txt"
            path.rename(backup)
            path.write_bytes(m.NOTE)
            try:
                with self.assertRaises(RuntimeError):
                    lab.check(("original.txt",))
            finally:
                path.unlink()
                backup.rename(path)
            lab.check()
            label = cases(m.sys.platform)[0][0]
            exe = m.shell_runtime(label)
            def mutate(*args, **kwargs):
                path.rename(backup)
                path.write_bytes(m.NOTE)
                return subprocess.CompletedProcess([], 0, b"cooperative\n", b"")
            try:
                with patch("scripts.m04_smoke.bounded", side_effect=mutate) as run:
                    with self.assertRaises(RuntimeError):
                        m.invoke(lab, label, exe, "cooperative")
                    run.assert_called_once()
            finally:
                if backup.exists():
                    path.unlink()
                    backup.rename(path)
            lab.check()

    def test_worker_identity_precondition(self):
        with m.laboratory() as lab:
            worker = m.Worker(lab, {})
            with self.assertRaises(RuntimeError):
                worker.owned_pid()
            self.assertFalse(worker.ready)
            self.assertIsNone(worker.process)

    def test_unowned_target_rejected_before_native_call(self):
        with m.laboratory() as lab:
            label = m.cases(m.sys.platform)[0][0]
            exe = m.shell_runtime(label)
            with patch("scripts.m04_smoke.bounded") as run:
                with self.assertRaises(RuntimeError):
                    m.invoke(lab, label, exe, "inspect", object())
                run.assert_not_called()
                with self.assertRaises(RuntimeError):
                    m.invoke(lab, label, exe, "inspect")
                run.assert_not_called()

    def test_cooperative_owned_worker(self):
        label = cases(m.sys.platform)[0][0]
        exe = m.shell_runtime(label)
        with m.laboratory() as lab:
            with m.Worker(lab, m.environment(lab, label, exe)) as worker:
                self.assertGreater(worker.owned_pid(), 0)
                nonce = worker.nonce
                worker.nonce = "wrong"
                try:
                    with self.assertRaises(RuntimeError):
                        worker.owned_pid()
                finally:
                    worker.nonce = nonce
                worker.finish()
                self.assertEqual(worker.process.returncode, 0)
                with self.assertRaises(RuntimeError):
                    worker.owned_pid()
            lab.check()

    def test_native_owned_cleanup(self):
        label = cases(m.sys.platform)[0][0]
        exe = m.shell_runtime(label)
        with m.laboratory() as lab:
            with m.Worker(lab, m.environment(lab, label, exe)) as worker:
                m.stop_owned(worker.process)
                self.assertIsNotNone(worker.process.returncode)
            lab.check()

    def test_worker_cleanup_after_exception(self):
        label = cases(m.sys.platform)[0][0]
        exe = m.shell_runtime(label)
        with m.laboratory() as lab:
            with self.assertRaisesRegex(RuntimeError, "fictional failure"):
                with m.Worker(lab, m.environment(lab, label, exe)) as worker:
                    raise RuntimeError("fictional failure")
            self.assertIsNotNone(worker.process.returncode)

    def test_timeout_cleanup(self):
        label = cases(m.sys.platform)[0][0]
        exe = m.shell_runtime(label)
        with m.laboratory() as lab:
            env = m.environment(lab, label, exe)
            spawned = []
            real_popen = subprocess.Popen
            def capture(*args, **kwargs):
                process = real_popen(*args, **kwargs)
                spawned.append(process)
                return process
            with patch("scripts.m04_smoke.subprocess.Popen", side_effect=capture):
                with self.assertRaisesRegex(RuntimeError, "shell timeout"):
                    m.bounded([str(m.verified_executable(m.sys.executable)), "-I", "-S",
                               "-B", "-c", "import time; time.sleep(3)"],
                              lab.work, env, timeout=.05)
            self.assertEqual(len(spawned), 1)
            self.assertIsNotNone(spawned[0].returncode)
            lab.check()

    def test_windows_retained_handle_identity_and_native_stop(self):
        expected = (42, 123, 456)  # synthetic identity, never used for a native effect
        m._verify_windows_handle(expected, (expected, m.WAIT_LIVE, m.STILL_ACTIVE),
                                 m.WAIT_LIVE, m.STILL_ACTIVE)
        for observed in (((43, 123, 456), m.WAIT_LIVE, m.STILL_ACTIVE),
                         ((42, 124, 456), m.WAIT_LIVE, m.STILL_ACTIVE),
                         ((42, 123, 457), m.WAIT_LIVE, m.STILL_ACTIVE),
                         (expected, m.WAIT_SIGNALED, 0),
                         (expected, m.WAIT_LIVE, 0)):
            with self.assertRaises(RuntimeError):
                m._verify_windows_handle(expected, observed, m.WAIT_LIVE, m.STILL_ACTIVE)
        if os.name == "nt":
            exe = m.shell_runtime("CMD")
            with m.laboratory() as lab:
                self.assertEqual(m.run_case(lab, "CMD", exe, m.Case("stop-process", 2)),
                                 "native-CMD-inspection+supervised-Windows-handle-stop")
            print("M04 M04-01 unit native Windows owned handle stop: verified", flush=True)
        else:
            print("M04 M04-01 unit identity controls: synthetic only on non-Windows", flush=True)

    def test_windows_retained_handle_failure_and_timeout(self):
        with m.laboratory() as lab:
            with patch("scripts.m04_smoke._request_windows_stop") as request:
                with self.assertRaises(RuntimeError):
                    m.Worker(lab, {}).terminate_windows_owned()
                request.assert_not_called()
            if os.name != "nt":
                print("M04 M04-01 unit unbound guard: synthetic only on non-Windows", flush=True)
                return
            exe = m.shell_runtime("CMD")
            env = m.environment(lab, "CMD", exe)
            with m.Worker(lab, env, retain_windows_identity=True) as worker:
                expected = worker._windows_identity
                # Mutate only the private expected creation identity, not any
                # actual handle/PID. A real owned child remains live.
                worker._windows_identity = (expected[0], expected[1], expected[2] + 1)
                try:
                    with patch("scripts.m04_smoke._request_windows_stop") as request:
                        with self.assertRaises(RuntimeError):
                            worker.terminate_windows_owned()
                        request.assert_not_called()
                finally:
                    worker._windows_identity = expected
                # Request and wait are mocked to prove timeout cannot be a
                # PASS. Context cleanup then uses the actual retained child.
                with patch("scripts.m04_smoke._request_windows_stop") as request, \
                        patch.object(worker.process, "wait",
                                     side_effect=subprocess.TimeoutExpired([], 5)):
                    with self.assertRaisesRegex(RuntimeError, "termination timeout"):
                        worker.terminate_windows_owned()
                    request.assert_called_once_with(worker._windows_handle)
                self.assertIsNone(worker.process.poll())
            self.assertIsNotNone(worker.process.returncode)
            self.assertTrue(worker._windows_handle.closed)
            lab.check()
            print("M04 M04-01 unit mismatch/timeout controls and native cleanup: verified",
                  flush=True)

    def test_windows_native_architecture_independent_oracle(self):
        for code, machine, architecture in ((0, 0x014c, "x86"), (5, 0x01c4, "arm"),
                                             (9, 0x8664, "amd64"), (12, 0xaa64, "arm64")):
            self.assertEqual(m.verify_windows_architecture_codes(code, machine), architecture)
        for code, machine in ((9, 0xaa64), (12, 0x8664), (65535, 0x8664),
                              (9, 0), (True, 0x014c)):
            with self.assertRaises(RuntimeError):
                m.verify_windows_architecture_codes(code, machine)
        if os.name == "nt":
            exe = m.shell_runtime("CMD")
            with m.laboratory() as lab:
                self.assertEqual(m.run_case(lab, "CMD", exe, m.Case("system-info", 1)),
                                 "native-CMD-version+supervised-Windows-architecture")
            print("M04 M04-02 unit native Windows architecture and CMD version: verified",
                  flush=True)
        else:
            with self.assertRaises(RuntimeError):
                m.windows_native_architecture()
            print("M04 M04-02 unit architecture mapping: synthetic only on non-Windows",
                  flush=True)

    def test_permission_restoration(self):
        label = cases(m.sys.platform)[0][0]
        exe = m.shell_runtime(label)
        with m.laboratory() as lab:
            p = lab.work / "note.txt"
            initial = m.readonly(p) if os.name == "nt" else m.mode(p)
            m.permission_case(lab, label, lambda key: m.invoke(lab, label, exe, key), True)
            if label in m.POSIX:
                with p.open("rb") as handle:
                    with self.assertRaises(RuntimeError):
                        lab.check(note_fd=handle.fileno())
                    with self.assertRaises(RuntimeError):
                        m.invoke(lab, label, exe, "cooperative", note_fd=handle.fileno())
            self.assertEqual(m.readonly(p) if os.name == "nt" else m.mode(p), initial)
            self.assertEqual(p.read_bytes(), m.NOTE)

    def test_acl_inspection_is_readonly(self):
        for label in ("CMD", *m.PS):
            table = m.command_table(label)
            self.assertIn("acl", table)
            self.assertNotRegex(table["acl"].lower(), r"set-acl|/grant|/deny|/reset|/remove")
            self.assertNotIn("acl", table["restrict"].lower())
            self.assertNotIn("acl", table["restore"].lower())

    def test_native_identity_and_process_oracle(self):
        good = subprocess.CompletedProcess([], 0, b"123 456\n", b"")
        m.verify_inspection("Bash", good, 123, 456)
        for row in (b"123 999\n", b"124 456\n", b"123 456\n123 456\n"):
            with self.assertRaises(RuntimeError):
                m.verify_inspection("Bash", subprocess.CompletedProcess([], 0, row, b""),
                                    123, 456)
        label = cases(m.sys.platform)[0][0]
        exe = m.shell_runtime(label)
        with m.laboratory() as lab:
            m.verify_identity(label, m.invoke(lab, label, exe, "uid"), 1)

    def test_owned_loopback_and_cleanup(self):
        with m.owned_listener() as (listener, address):
            self.assertEqual(address[0], "127.0.0.1")
            m.exchange(listener, address)
            with self.assertRaises(RuntimeError):
                m.exchange(listener, ("192.0.2.10", address[1]))
        self.assertEqual(listener.fileno(), -1)
        m.verify_network_fixture(subprocess.CompletedProcess([], 0, m.NETWORK, b""))
        with self.assertRaises(RuntimeError):
            m.verify_network_fixture(subprocess.CompletedProcess([], 0,
                                     m.NETWORK.replace(b"127.0.0.1", b"192.0.2.11"), b""))

    def test_discriminating_errors(self):
        label = cases(m.sys.platform)[0][0]
        exe = m.shell_runtime(label)
        with m.laboratory() as lab:
            call = lambda key: m.invoke(lab, label, exe, key)
            m.records(label, call("missing"), ("absent",))
            evidence = m.denial_case(lab, label, call, exe)
            expected = ("native-access-denial+restored-read"
                        if label in m.POSIX and os.geteuid() != 0 else "fictional-access+native-read")
            self.assertEqual(evidence, expected)
            lab.add("missing.txt", b"not absent")
            with self.assertRaises(RuntimeError):
                m.records(label, call("missing"), ("absent",))

    def test_stream_oracles_and_privacy(self):
        for label in m.LABELS:
            m.records(label, subprocess.CompletedProcess([], 0, b"ready\n", b""), ("ready",))
            for status, out, err in ((1, b"ready\n", b""), (0, b"ready \n", b""),
                                     (0, b"ready", b""), (0, b"ready\nextra\n", b""),
                                     (0, b"ready\n", b"fictional-private-output")):
                with self.assertRaises(RuntimeError) as caught:
                    m.records(label, subprocess.CompletedProcess([], status, out, err), ("ready",))
                self.assertNotIn("fictional-private-output", str(caught.exception))
        with self.assertRaises(RuntimeError):
            m.records("Bash", subprocess.CompletedProcess([], 0, b"ready\r\n", b""), ("ready",))

    def test_ps51_fixed_command_transport_and_ps7_unchanged(self):
        for label in m.PS:
            for key, command in m.command_table(label).items():
                argv = m.powershell_argv(label, Path("fixed.exe"), key)
                self.assertEqual(argv[:3], ["fixed.exe", "-NoProfile", "-NonInteractive"])
                if label == "Windows PowerShell":
                    self.assertEqual(argv[3], "-Command")
                    payload = argv[4]
                else:
                    self.assertEqual(argv[3], "-EncodedCommand")
                    payload = base64.b64decode(argv[4], validate=True).decode("utf-16-le")
                self.assertEqual(payload, "$ErrorActionPreference = 'Stop'; "
                                 "$env:PSModulePath = $env:M04_MODULES; " + command)
            with self.assertRaises(m.GuardError):
                m.powershell_argv(label, Path("fixed.exe"), "arbitrary")
        with self.assertRaises(m.GuardError):
            m.powershell_argv("CMD", Path("fixed.exe"), "inspect")

    def test_ps51_diagnostic_does_not_accept_or_expose_streams(self):
        private = b"private-fictional-identifier"
        err = b'#< CLIXML\r\n<S S="Progress">' + private + b'</S>'
        shape = m.stream_shape(err)
        self.assertIn("clixml", shape)
        self.assertIn("progress", shape)
        self.assertNotIn(private.decode(), shape)
        self.assertIn("bom=utf16le", m.stream_shape(b"\xff\xfeX\x00"))
        with self.assertRaises(m.GuardError):
            m.stream_shape(b"x" * (m.MAX_OUTPUT + 1))
        for out, stderr in ((b"ready\r\n", err), (b"ready \r\n", b""),
                            (b"ready\r\n" + private, b"")):
            captured = io.StringIO()
            with redirect_stdout(captured), self.assertRaises(m.GuardError):
                m.records("Windows PowerShell",
                          subprocess.CompletedProcess([], 0, out, stderr), ("ready",))
            self.assertIn("stdout_match=", captured.getvalue())
            self.assertNotIn(private.decode(), captured.getvalue())
        m.records("Windows PowerShell",
                  subprocess.CompletedProcess([], 0, b"ready\r\n", b""), ("ready",))

    def test_inventory_diagnostic_is_private_and_fail_closed(self):
        with m.laboratory() as lab:
            extra = lab.work / "private-fictional-job.ps1"
            extra.write_bytes(b"fictional")
            try:
                captured = io.StringIO()
                with redirect_stdout(captured), self.assertRaises(m.GuardError):
                    lab.check()
                report = captured.getvalue()
                self.assertIn("missing=0 extra=1", report)
                self.assertIn("ps1=1", report)
                self.assertNotIn(extra.name, report)
                self.assertNotIn(str(lab.root), report)
                self.assertEqual(lab.sentinel.read_bytes(), m.SENTINEL)
            finally:
                extra.unlink()

    def test_cleanup_diagnostic_preserves_failure(self):
        lab = m.Lab()
        captured = io.StringIO()
        try:
            with patch.object(m, "Lab", return_value=lab):
                with patch.object(lab, "close", side_effect=m.GuardError("guarded cleanup")):
                    with redirect_stdout(captured), self.assertRaises(m.GuardError) as caught:
                        with m.laboratory():
                            raise RuntimeError("private-fictional-primary")
            self.assertEqual(str(caught.exception), "guarded cleanup")
            self.assertIsInstance(caught.exception.__context__, RuntimeError)
            self.assertIn("phase=laboratory primary_exception=1", captured.getvalue())
            self.assertNotIn("private-fictional-primary", captured.getvalue())
        finally:
            lab.close()

    def test_ps51_job_stage_diagnostics_are_fixed_and_failure_only(self):
        for key, terminal_stage in (("background", "verify-output"),
                                    ("stop-job", "verify-stop")):
            ps51 = m.command_table("Windows PowerShell")[key]
            ps7 = m.command_table("PowerShell 7")[key]
            self.assertIn("function Write-M04JobFailure", ps51)
            self.assertNotIn("M04-JOB-DIAG", ps7)
            for stage in ("create", "readiness", "identity-record", "identity-handle",
                          terminal_stage, "cleanup-stop", "cleanup-remove",
                          "cleanup-verify", "cleanup-host-wait", "cleanup-host-dispose"):
                self.assertIn("$m04Stage = '" + stage + "'", ps51)
            self.assertEqual(ps51.count("catch { Write-M04JobFailure $m04Stage $_; throw }"), 4)
            self.assertNotIn("Exception.Message", ps51)
            self.assertNotIn("Out-File", ps51)
            self.assertIn("Stop-Job -Job $j -ErrorAction Stop", ps51)
            self.assertIn("Remove-Job -Job $j -ErrorAction Stop", ps51)
            self.assertIn("$p.WaitForExit(5000)", ps51)
            self.assertNotIn("Write-M04JobFailure", ps7)
        self.assertNotIn("Write-M04JobFailure", m.command_table("Windows PowerShell")["foreground"])

    def test_job_diagnostics_reject_unknown_fields_and_never_accept_stderr(self):
        marker = (b"M04-JOB-DIAG stage=create category=OpenError "
                  b"kind=PSRemotingTransportException id=CannotStartJob")
        private = b"private-fictional-path-or-id"
        invalid = (b"M04-JOB-DIAG stage=create category=OpenError kind=RuntimeException id="
                   + private)
        stderr = marker + b"\r\n" + invalid + b"\r\n" + private + b"\r\n"
        reports, bad, overflow = m.job_failure_diagnostics(stderr)
        self.assertEqual(reports, (("create", "OpenError", "PSRemotingTransportException",
                                   "CannotStartJob"),))
        self.assertEqual((bad, overflow), (1, 0))
        self.assertNotIn(private.decode(), repr(reports))
        self.assertEqual(m.job_failure_diagnostics((marker + b"\n") * 10)[1:], (0, 2))
        with self.assertRaises(m.GuardError):
            m.job_failure_diagnostics(b"x" * (m.MAX_OUTPUT + 1))
        with redirect_stdout(io.StringIO()), self.assertRaises(m.GuardError):
            m.records("Windows PowerShell",
                      subprocess.CompletedProcess([], 0, b"done\r\n", stderr), ("done",))

    def test_inventory_type_diagnostics_reject_without_traversal_or_deletion(self):
        with m.laboratory() as lab:
            unknown = lab.work / "private-fictional-directory"
            unknown.mkdir()
            nested = unknown / "private-fictional-nested.txt"
            nested.write_bytes(b"private-fictional-content")
            other = lab.work / "private-fictional-file"
            other.write_bytes(b"private-fictional-content")
            try:
                captured = io.StringIO()
                with redirect_stdout(captured), self.assertRaises(m.GuardError):
                    lab.check()
                report = captured.getvalue()
                self.assertIn("directory=1", report)
                self.assertIn("regular=1", report)
                self.assertIn("extensionless=2", report)
                for private in (unknown.name, nested.name, other.name, str(lab.root),
                                "private-fictional-content"):
                    self.assertNotIn(private, report)
                self.assertEqual(nested.read_bytes(), b"private-fictional-content")
                self.assertEqual(other.read_bytes(), b"private-fictional-content")
                self.assertEqual(lab.sentinel.read_bytes(), m.SENTINEL)
                self.assertEqual(m.inventory_entry_kind(lab.work / "missing"), "unavailable")
            finally:
                nested.unlink()
                unknown.rmdir()
                other.unlink()

    def test_ps51_readiness_substages_and_context_privacy(self):
        for key in ("background", "stop-job"):
            command = m.command_table("Windows PowerShell")[key]
            for stage in ("readiness-deadline", "readiness-first-receive",
                          "readiness-repeat-receive", "readiness-count",
                          "readiness-sleep", "readiness-condition"):
                self.assertIn("$m04Stage = '" + stage + "'", command)
            self.assertIn("M04-JOB-CONTEXT", command)
            self.assertNotIn("M04-JOB-CONTEXT", m.command_table("PowerShell 7")[key])
        valid = (b"M04-JOB-CONTEXT origin=child-match command=Set-Location "
                 b"parent=Failed child=Failed")
        private = b"private-fictional-value"
        invalid = b"M04-JOB-CONTEXT origin=child-match command=" + private + b" parent=Failed child=Failed"
        reports, bad, overflow = m.job_context_diagnostics(valid + b"\r\n" + invalid + b"\n")
        self.assertEqual(reports, (("child-match", "Set-Location", "Failed", "Failed"),))
        self.assertEqual((bad, overflow), (1, 0))
        self.assertNotIn(private.decode(), repr(reports))
        self.assertEqual(m.job_context_diagnostics((valid + b"\n") * 10)[1:], (0, 2))
        dotted = (b"M04-JOB-DIAG stage=readiness-first-receive category=InvalidArgument "
                  b"kind=PSArgumentNullException id=System.Management.Automation.PSArgumentNullException")
        self.assertEqual(m.job_failure_diagnostics(dotted)[0][0][-1],
                         "System.Management.Automation.PSArgumentNullException")

    def test_documents_probe_fixture_and_unknown_directory_rejection(self):
        with m.laboratory() as lab:
            path = lab.root / "home" / "Documents"
            self.assertEqual(m.inventory_entry_kind(path), "unavailable")
            lab.prepare_home_documents()
            self.assertEqual(m.inventory_entry_kind(path), "directory")
            self.assertIn(path, lab.dirs)
            with self.assertRaises(m.GuardError):
                lab.prepare_home_documents()
            unexpected = lab.work / "Documents"
            unexpected.mkdir()
            try:
                captured = io.StringIO()
                with redirect_stdout(captured), self.assertRaises(m.GuardError):
                    lab.check()
                self.assertIn("documents=1", captured.getvalue())
                self.assertTrue(unexpected.is_dir())
                self.assertEqual(lab.sentinel.read_bytes(), m.SENTINEL)
            finally:
                unexpected.rmdir()

    def test_ps51_comparison_uses_fresh_labs_and_exact_oracle(self):
        observations = []
        def fake_invoke(lab, label, executable, key):
            observations.append((lab.outer, label, key,
                                 (lab.root / "home" / "Documents").is_dir()))
            return subprocess.CompletedProcess([], 0, b"done\r\n",
                                               b"unexpected" if len(observations) == 1 else b"")
        captured = io.StringIO()
        with patch.object(m, "invoke", side_effect=fake_invoke), redirect_stdout(captured):
            self.assertFalse(m.ps51_documents_probes(Path("fixed.exe")))
        self.assertEqual(len(observations), 2)
        self.assertNotEqual(observations[0][0], observations[1][0])
        self.assertEqual([x[1:] for x in observations],
                         [("Windows PowerShell", "background", False),
                          ("Windows PowerShell", "background", True)])
        self.assertIn("variant=baseline: NOT-VERIFIED", captured.getvalue())
        self.assertIn("variant=documents: VERIFIED", captured.getvalue())
        self.assertNotIn(str(observations[0][0]), captured.getvalue())
        self.assertTrue(all(not x[0].exists() for x in observations))
        # A failure in the laboratory guard is never accepted as a probe success.
        with patch.object(m, "laboratory", side_effect=m.GuardError("guarded")), redirect_stdout(io.StringIO()):
            self.assertFalse(m.ps51_documents_probes(Path("fixed.exe")))

    def test_comparison_unverified_process_cleanup_fails_closed(self):
        cases = (
            RuntimeError("owned child cleanup not confirmed"),
            subprocess.CompletedProcess([], 1, b"", b"private-fictional-cleanup"),
            subprocess.CompletedProcess([], 0, b"done\r\n", b"private-fictional-uncertain-cleanup"),
            subprocess.CompletedProcess([], 0, b"", b""),
        )
        for outcome in cases:
            with self.subTest(outcome=type(outcome).__name__):
                captured = io.StringIO()
                if isinstance(outcome, Exception):
                    invoke = patch.object(m, "invoke", side_effect=outcome)
                else:
                    invoke = patch.object(m, "invoke", return_value=outcome)
                with invoke, redirect_stdout(captured):
                    self.assertFalse(m.ps51_documents_probes(Path("fixed.exe")))
                self.assertEqual(captured.getvalue().count("guard=FAILED"), 2)
                self.assertNotIn("guard=PASS", captured.getvalue())
                self.assertNotIn("private-fictional", captured.getvalue())
        with patch.object(m, "invoke", return_value=subprocess.CompletedProcess(
                [], 0, b"done\r\n", b"")), redirect_stdout(io.StringIO()):
            self.assertTrue(m.ps51_documents_probes(Path("fixed.exe")))

    def test_approved_legacy_scope_exact_and_nonexecuting(self):
        slots = [(label, case) for platform in ("linux", "win32", "darwin")
                 for label, _, _ in cases(platform) for case in m.planned_cases()]
        excluded = [(label, case) for label, case in slots if m.illustrative_case(label, case)]
        self.assertEqual(len(slots), 108)
        self.assertEqual(excluded, [("Windows PowerShell", m.Case("jobs", 2)),
                                    ("Windows PowerShell", m.Case("stop-process", 2))])
        self.assertEqual(len(slots) - len(excluded), 106)
        with patch.object(m, "environment") as env, patch.object(m, "bounded") as launch:
            for label, case in excluded:
                with self.assertRaises(m.GuardError):
                    m.run_case(None, label, None, case)
                with self.assertRaises(m.GuardError):
                    m.invoke(None, label, None, "background" if case.name == "jobs" else "stop-job")
            env.assert_not_called()
            launch.assert_not_called()

    def test_revised_scope_summary_and_required_failure_gate(self):
        from contextlib import nullcontext
        for platform, planned, required, illustrative, full, partial in (
                ("linux", 18, 18, 0, 9, 0), ("win32", 54, 52, 2, 25, 2),
                ("darwin", 36, 36, 0, 18, 0)):
            with patch.object(m, "cases", return_value=cases(platform)), \
                 patch.object(m, "shell_runtime", return_value=Path("fixed")), \
                 patch.object(m, "laboratory", side_effect=lambda: nullcontext(object())) as lab, \
                 patch.object(m, "run_case", return_value="synthetic-control") as run_case, \
                 patch.object(m, "ps51_documents_probes") as old_probe, \
                 redirect_stdout(io.StringIO()) as report:
                self.assertTrue(m.run())
            self.assertEqual(run_case.call_count, required)
            self.assertEqual(lab.call_count, required)
            old_probe.assert_not_called()
            self.assertEqual(report.getvalue().count(": ILLUSTRATIVE"), illustrative)
            self.assertEqual(report.getvalue().count(": VERIFIED"), required)
            self.assertIn(f"planned={planned}; required_native={required}; "
                          f"principal_cases={required}; illustrative={illustrative}; failed_or_hold=0; "
                          f"full_groups={full}; partial_groups={partial}", report.getvalue())
            self.assertTrue(all(not m.illustrative_case(call.args[1], call.args[3])
                                for call in run_case.call_args_list))
        def fail_required(lab, label, executable, case):
            if label == "Windows PowerShell" and case == m.Case("jobs", 1):
                raise m.GuardError("required failure")
            return "synthetic-control"
        with patch.object(m, "cases", return_value=cases("win32")), \
             patch.object(m, "shell_runtime", return_value=Path("fixed")), \
             patch.object(m, "laboratory", side_effect=lambda: nullcontext(object())), \
             patch.object(m, "run_case", side_effect=fail_required), redirect_stdout(io.StringIO()):
            self.assertFalse(m.run())
        with patch.object(m, "cases", return_value=cases("win32")), \
             patch.object(m, "shell_runtime", side_effect=RuntimeError("unavailable")), \
             patch.object(m, "laboratory") as lab, redirect_stdout(io.StringIO()) as report:
            self.assertFalse(m.run())
            lab.assert_not_called()
        self.assertIn("required_native=52; principal_cases=0; illustrative=2; failed_or_hold=52",
                      report.getvalue())

    def test_documentary_preconditions_and_parity(self):
        specs = ("docs/specs/processes-permissions/README.md",
                 "docs/specs/processes-permissions/README.pt-BR.md",
                 "docs/specs/processes-permissions/README.es.md")
        self.assertIn(list(specs), list(required_groups()))
        for name in m.NAMES:
            codes = []
            for suffix in ("", ".pt-BR", ".es"):
                body = (ROOT / "modules/m04" / name / ("README" + suffix + ".md")).read_text(
                    encoding="utf-8")
                self.assertEqual(len(re.findall(r"^## ", body, re.M)), 10)
                self.assertIn("docs/specs/processes-permissions/README", body)
                self.assertIn("PowerShell 5.1/7", body)
                codes.append(re.findall(r"\x60([^\x60\n]+)\x60", body))
            self.assertEqual(codes[0], codes[1])
            self.assertEqual(codes[0], codes[2])


if __name__ == "__main__":
    unittest.main()
