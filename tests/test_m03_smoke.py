"""Regression controls for M03 fixed environment isolation."""
import os
import re
import shutil
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from scripts.m03_smoke import (CASE_NAMES, LABELS, Step, child_environment, fixed_cases,
                                fixture, invoke, prepare, require_state, run_group, verify_result,
                                startup_cases, PS_SETUP, PS_TIMEOUT, DEFAULT_TIMEOUT,
                                require_runtime, RUNTIME_DIRS)
from scripts.shell_smoke import cases


DOC_PRINTF = {
    "environment": rb"""printf '%s\n' "${M03_VALUE-unset}" """.rstrip(),
    "variable-scope": rb"""printf '%s\n' "${M03_SHARED-unset}" """.rstrip(),
    "environment-diagnostics": rb"""printf '%s\n' "${M03_SETTING-unset}" """.rstrip(),
    "aliases": rb"m03func() { printf '%s\n' function-marker; }",
}



def documentary_format_ok(data, command):
    snippets = re.findall(rb"\x60([^\x60\r\n]+)\x60", data)
    formats = [m for snippet in snippets for m in re.findall(rb"%s(\\+)n", snippet)]
    return snippets.count(command) == 1 and formats == [b"\\"]


def result(stdout=b"", stderr=b"", code=0):
    return SimpleNamespace(stdout=stdout, stderr=stderr, returncode=code)



# Fixed, separately counted FMA-14 controls. The legacy pair is retained
# only to diagnose CI-05.02 on native CMD, never as an acceptance oracle.
def cmd_marker_cases(legacy=False):
    if legacy:
        reset = 'set "M03_VALUE="& set "M03_LOCAL="& set "M03_SHARED="& '
        body = ('if defined M03_VALUE (echo inherited) else echo unset'
                '& set "M03_SHARED=child"& "%M03_SHELL%" /d /c '
                '"if defined M03_LOCAL (echo inherited) else echo unset"')
        records = (("inherited", "inherited"), ("unset", "unset"))
    else:
        # Explicit /s at both CMD boundaries, grouped IF branches, no
        # whitespace before command separators, and exact child shared value.
        reset = 'set "M03_VALUE="&set "M03_LOCAL="&set "M03_SHARED="&'
        body = ('if defined M03_VALUE (echo inherited) else (echo unset)'
                '&set "M03_SHARED=child"&&"%M03_SHELL%" /d /v:off /s /c '
                '"set M03_SHARED&&if defined M03_LOCAL (echo inherited) else (echo unset)"')
        records = (("inherited", "M03_SHARED=child", "inherited"),
                   ("unset", "M03_SHARED=child", "unset"))
    return ((body, records[0]), (reset + body, records[1]))


def cmd_marker_transport(executable, command, legacy=False):
    if command not in [item[0] for item in cmd_marker_cases(legacy)]:
        raise ValueError("not a fixed CMD marker command")
    path = str(executable)
    if not path or any(c in path for c in ('"', "\r", "\n", "\0")):
        raise ValueError("invalid CMD executable path")
    prefix = " /d /s /c " if legacy else " /d /v:off /s /c "
    return '"' + path + '"' + prefix + '"' + command + '"'


def marker_stream_flags(label, records, got):
    """Exact comparison flags; whitespace contrast is diagnostic only."""
    expected = [b"".join(x.encode("ascii") + b"\n" for x in records)]
    if label not in ("Bash", "Zsh"):
        expected.append(b"".join(x.encode("ascii") + b"\r\n" for x in records))
    matched = got.stdout in expected
    # Detect a trailing-space-only difference without exposing the stream.
    # Do not use the transformed bytes to accept a result.
    trimmed = re.sub(rb"[ \t]+(?=\r?\n)", b"", got.stdout)
    return (got.returncode, matched, got.stderr == b"",
            not matched and trimmed in expected)


def marker_probe(root, label, executable, smoke, env, command, records, index,
                 legacy=False):
    mode = "legacy" if legacy else "acceptance"
    if label == "CMD":
        argv = cmd_marker_transport(executable, command, legacy)
        options = {"executable": str(executable)}
    else:
        argv = [str(executable), *smoke[1:-1],
                (PS_SETUP if label in ("Windows PowerShell", "PowerShell 7") else "") + command]
        options = {}
    print(f"M03 FMA-14 {label} {mode} case={index}: START", flush=True)
    require_state(root, label)
    try:
        got = subprocess.run(argv, cwd=root / "work", env=env,
                             stdin=subprocess.DEVNULL, capture_output=True,
                             timeout=PS_TIMEOUT if label in ("Windows PowerShell", "PowerShell 7") else DEFAULT_TIMEOUT,
                             **options)
    except (OSError, subprocess.TimeoutExpired):
        raise RuntimeError(f"M03 FMA-14 {label} {mode} case={index}: launch-or-timeout") from None
    finally:
        require_state(root, label)
    status, stdout_match, stderr_empty, trailing_space_only = marker_stream_flags(label, records, got)
    print(f"M03 FMA-14 {label} {mode} case={index}: status={status}; "
          f"stdout_match={stdout_match}; stderr_empty={stderr_empty}; "
          f"trailing_space_only={trailing_space_only}", flush=True)
    if not legacy:
        # Same strict oracle as the original suite: no normalization.
        verify_result(label, Step("fixed marker reset", records), got)
        print(f"M03 FMA-14 {label} acceptance case={index}: VERIFIED", flush=True)
    return status, stdout_match, stderr_empty, trailing_space_only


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


    def test_powershell_runtime_allowlist(self):
        with tempfile.TemporaryDirectory() as folder:
            top = Path(folder).resolve()
            root = top / "lab"
            root.mkdir()
            prepare(root, "Windows PowerShell")
            system = top / "system"
            (system / "System32").mkdir(parents=True)
            (system / "System32" / "cmd.exe").write_bytes(b"fixture")
            for label in ("Windows PowerShell", "PowerShell 7"):
                runtime = top / label
                modules = runtime / "Modules"
                modules.mkdir(parents=True)
                for name in ("Microsoft.PowerShell.Management", "Microsoft.PowerShell.Utility"):
                    path = modules / name
                    path.mkdir()
                    (path / (name + ".psd1")).write_bytes(b"fixture")
                exe = runtime / "powershell.exe"
                exe.write_bytes(b"fixture")
                for step in fixed_cases(label)["path-variable"]:
                    with patch("scripts.m03_smoke.os.environ",
                               {"PATH": "untrusted", "PSModulePath": "untrusted",
                                "M03_FAKE_SECRET": "fictional", "BASH_ENV": "untrusted"}):
                        env = child_environment(root, label, exe, step, system)
                    order = ("second", "first") if step.reverse else ("first", "second")
                    self.assertEqual(env["PATH"], ";".join(
                        [str(root / n) for n in order] + [str(system / "System32")]))
                    self.assertEqual(env["PSModulePath"], str(modules))
                    self.assertEqual(env["M03_MODULES"], str(modules))
                    self.assertEqual(env["PSModuleAnalysisCachePath"],
                                     str(root / "cache" / "ModuleAnalysisCache"))
                    self.assertEqual(env["POWERSHELL_TELEMETRY_OPTOUT"], "1")
                    self.assertNotIn("M03_FAKE_SECRET", env)
                    self.assertNotIn("BASH_ENV", env)
                    self.assertNotIn("untrusted", env.values())
                with patch("scripts.m03_smoke.subprocess.run", return_value=result(b"fictional\n")) as run:
                    step = fixed_cases(label)["environment"][0]
                    invoke(root, label, exe, ("-NoProfile", "-NonInteractive", "-Command"), step, system)
                    args, kwargs = run.call_args
                    self.assertEqual(args[0][-1], PS_SETUP + step.command)
                    self.assertEqual(kwargs["timeout"], PS_TIMEOUT)
                (modules / "Microsoft.PowerShell.Management" /
                 "Microsoft.PowerShell.Management.psd1").unlink()
                with patch("scripts.m03_smoke.subprocess.run") as run:
                    with self.assertRaises(OSError):
                        invoke(root, label, exe, ("-NoProfile", "-NonInteractive", "-Command"),
                               step, system)
                    run.assert_not_called()

    def test_startup_probe_inventory(self):
        for label in LABELS:
            probes = startup_cases(label)
            self.assertEqual(len(probes), 2 if label in ("Windows PowerShell", "PowerShell 7") else 0)
            if probes:
                self.assertEqual(probes[0].records, ("5" if label == "Windows PowerShell" else "7",))
                self.assertEqual(probes[1].records, ("provider-ok",))
                self.assertEqual(probes[1].marker, ("M03_VALUE", "fictional"))
                self.assertTrue(all(p not in [s for g in fixed_cases(label).values() for s in g]
                                    for p in probes))

    def test_timeout_does_not_disclose_output_or_argv(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root, "Bash")
            step = fixed_cases("Bash")["environment"][0]
            failure = subprocess.TimeoutExpired(["fictional-private-argv"], DEFAULT_TIMEOUT,
                                                output=b"fictional-private-output",
                                                stderr=b"fictional-private-error")
            with patch("scripts.m03_smoke.subprocess.run", side_effect=failure):
                with self.assertRaisesRegex(RuntimeError, "^M03 subprocess timeout after 20 seconds$") as caught:
                    invoke(root, "Bash", "/bin/bash", ("--noprofile", "--norc", "-c"), step)
                self.assertTrue(caught.exception.__suppress_context__)
            with patch("scripts.m03_smoke.invoke", side_effect=RuntimeError("M03 subprocess timeout after 20 seconds")):
                with self.assertRaisesRegex(RuntimeError, "^M03 Bash environment step=1: timeout$"):
                    run_group(root, "Bash", "/bin/bash", (), "environment")

    def test_documentary_printf_exact_bytes(self):
        root = Path(__file__).resolve().parents[1]
        for lesson, command in DOC_PRINTF.items():
            for suffix in ("", ".pt-BR", ".es"):
                path = root / "modules" / "m03" / lesson / ("README" + suffix + ".md")
                data = path.read_bytes()
                self.assertTrue(documentary_format_ok(data, command), str(path))
                mutated = data.replace(command, command.replace(b"%s\\n", b"%s\\\\n"))
                self.assertNotEqual(mutated, data)
                self.assertFalse(documentary_format_ok(mutated, command), str(path))

    def test_documentary_printf_native_bash(self):
        # Do not execute Markdown. Fixed byte literals are compared separately
        # to the docs; only these independently enumerated commands execute.
        if sys.platform == "win32":
            return
        exe = shutil.which("bash")
        self.assertIsNotNone(exe)
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root, "Bash")
            baseline = child_environment(root, "Bash", Path(exe).resolve(),
                                         fixed_cases("Bash")["environment"][1])
            probes = (
                ("environment", {}, b"unset\n"),
                ("environment", {"M03_VALUE": "fictional"}, b"fictional\n"),
                ("variable-scope", {}, b"unset\n"),
                ("variable-scope", {"M03_SHARED": "child"}, b"child\n"),
                ("environment-diagnostics", {"M03_SETTING": "alpha"}, b"alpha\n"),
                ("environment-diagnostics", {"M03_SETTING": "beta"}, b"beta\n"),
                ("aliases", {}, b"function-marker\n"),
            )
            for lesson, marker, expected in probes:
                command = DOC_PRINTF[lesson]
                if lesson == "aliases":
                    command += b"; m03func"
                got = subprocess.run([exe, "--noprofile", "--norc", "-c", command.decode("ascii")],
                                     cwd=root / "work", env={**baseline, **marker},
                                     stdin=subprocess.DEVNULL, capture_output=True, timeout=20)
                self.assertEqual((got.returncode, got.stdout, got.stderr), (0, expected, b""))
            bad = subprocess.run([exe, "--noprofile", "--norc", "-c", r"printf '%s\\n' fictional"],
                                 cwd=root / "work", env=baseline, stdin=subprocess.DEVNULL,
                                 capture_output=True, timeout=20)
            self.assertEqual((bad.returncode, bad.stdout, bad.stderr), (0, b"fictional\\n", b""))
            require_state(root, "Bash")
            print("M03 documentary Bash controls: 7 positive, 1 negative")


    def test_runtime_cache_regular_and_absent(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root, "Bash")
            require_runtime(root)
            for name in RUNTIME_DIRS:
                nested = root / name / "nested"
                nested.mkdir()
                (nested / "ordinary").write_bytes(b"runtime data")
            cache = root / "cache" / "ModuleAnalysisCache"
            cache.write_bytes(b"cache bytes may change")
            (root / "home" / "history").write_bytes(b"fictional history")
            require_state(root, "Bash")
            cache.write_bytes(b"new ordinary cache")
            require_state(root, "Bash")
            cache.unlink()
            require_state(root, "Bash")

    def test_runtime_cache_alias_and_type_rejections(self):
        with tempfile.TemporaryDirectory() as folder:
            top = Path(folder).resolve()
            outside = top / "outside"
            outside.write_bytes(b"fictional sentinel")
            root = top / "lab"
            root.mkdir()
            prepare(root, "Bash")
            cache = root / "cache" / "ModuleAnalysisCache"
            cache.mkdir()
            with self.assertRaises(RuntimeError):
                require_runtime(root)
            cache.rmdir()
            os.link(outside, cache)
            with self.assertRaises(RuntimeError):
                require_runtime(root)
            cache.unlink()
            if sys.platform != "win32":
                cache.symlink_to(outside)
                with self.assertRaises(RuntimeError):
                    require_runtime(root)
                cache.unlink()
                cache.symlink_to(top / "missing")
                with self.assertRaises(RuntimeError):
                    require_runtime(root)
                cache.unlink()
            # Simulated reparse metadata for an otherwise regular file.
            cache.write_bytes(b"ordinary")
            original = Path.lstat
            def reparse(path, *args, **kwargs):
                info = original(path, *args, **kwargs)
                if path == cache:
                    return SimpleNamespace(st_mode=info.st_mode, st_nlink=info.st_nlink,
                                           st_file_attributes=0x400)
                return info
            with patch.object(type(cache), "lstat", reparse):
                with self.assertRaises(RuntimeError):
                    require_runtime(root)
            cache.unlink()
            self.assertEqual(outside.read_bytes(), b"fictional sentinel")

    def test_runtime_directory_alias_rejections(self):
        with tempfile.TemporaryDirectory() as folder:
            top = Path(folder).resolve()
            outside = top / "outside"
            outside.mkdir()
            sentinel = outside / "sentinel"
            sentinel.write_bytes(b"fictional sentinel")
            root = top / "lab"
            root.mkdir()
            prepare(root, "Bash")
            for name in RUNTIME_DIRS:
                target = root / name
                target.rmdir()
                target.write_bytes(b"not a directory")
                with self.assertRaises(RuntimeError):
                    require_runtime(root)
                target.unlink()
                if sys.platform != "win32":
                    target.symlink_to(outside, target_is_directory=True)
                    with self.assertRaises(RuntimeError):
                        require_runtime(root)
                    target.unlink()
                target.mkdir()
                # Simulate a junction without touching an actual user path.
                with patch.object(type(target), "is_junction", create=True,
                                  new=lambda path: path == target):
                    with self.assertRaises(RuntimeError):
                        require_runtime(root)
            if sys.platform == "win32":
                # Native Windows junction in the disposable lab; no elevation.
                import _winapi
                target = root / "cache" / "junction"
                _winapi.CreateJunction(str(outside), str(target))
                try:
                    with self.assertRaises(RuntimeError):
                        require_runtime(root)
                finally:
                    target.rmdir()
            self.assertEqual(sentinel.read_bytes(), b"fictional sentinel")

    def test_runtime_alias_stops_before_launch(self):
        with tempfile.TemporaryDirectory() as folder:
            top = Path(folder).resolve()
            root = top / "lab"
            root.mkdir()
            prepare(root, "Bash")
            outside = top / "outside"
            outside.write_bytes(b"fictional sentinel")
            os.link(outside, root / "cache" / "ModuleAnalysisCache")
            with patch("scripts.m03_smoke.invoke") as run:
                with self.assertRaises(RuntimeError):
                    run_group(root, "Bash", "/bin/bash", (), "environment")
                run.assert_not_called()
            self.assertEqual(outside.read_bytes(), b"fictional sentinel")

    def test_runtime_mutation_first_and_last_step(self):
        for mutation_step in (1, 2):
            for fail in (False, True):
                with self.subTest(step=mutation_step, failed=fail), tempfile.TemporaryDirectory() as folder:
                    top = Path(folder).resolve()
                    root = top / "lab"
                    root.mkdir()
                    prepare(root, "Bash")
                    outside = top / "outside"
                    outside.write_bytes(b"fictional sentinel")
                    calls = []
                    def change(*args):
                        calls.append(1)
                        if len(calls) == mutation_step:
                            os.link(outside, root / "cache" / "ModuleAnalysisCache")
                            if fail:
                                raise RuntimeError("fictional launch failure")
                        return result(b"fictional\n" if len(calls) == 1 else b"unset\n")
                    with patch("scripts.m03_smoke.invoke", side_effect=change) as run:
                        with self.assertRaisesRegex(RuntimeError, "validation-or-launch"):
                            run_group(root, "Bash", "/bin/bash", (), "environment")
                        self.assertEqual(run.call_count, mutation_step)
                    self.assertEqual(outside.read_bytes(), b"fictional sentinel")

    def test_native_inherited_marker_reset(self):
        # Fixed independent commands, never extracted from learner Markdown.
        # Seed only fictional markers, demonstrate inherited state and cleanup.
        for label, smoke, _ in cases(sys.platform):
            executable = Path(shutil.which(smoke[0])).resolve(strict=True)
            with tempfile.TemporaryDirectory() as folder:
                root = Path(folder).resolve()
                prepare(root, label)
                env = child_environment(root, label, executable,
                                        fixed_cases(label)["environment"][1],
                                        os.environ.get("SystemRoot") if sys.platform == "win32" else None)
                env.update({"M03_VALUE": "fictional-inherited", "M03_LOCAL": "fictional-inherited"})
                if label in ("Bash", "Zsh"):
                    flags = "--noprofile --norc" if label == "Bash" else "-f"
                    reset = "set +a; unset M03_VALUE M03_LOCAL M03_SHARED || exit 1; "
                    body = ('printf "%s\\n" "${M03_VALUE-unset}"; M03_LOCAL=local; export M03_SHARED=child; '
                            '"$M03_SHELL" ' + flags +
                            ' -c \'printf "%s\\n" "${M03_SHARED-unset}|${M03_LOCAL-unset}"\'')
                    records = (("fictional-inherited", "child|local"), ("unset", "child|unset"))
                elif label == "CMD":
                    # Both controls verify M03_SHARED inside the nested child,
                    # and compare local marker presence/absence independently.
                    for index, (command, expected) in enumerate(cmd_marker_cases(), 1):
                        marker_probe(root, label, executable, smoke, env, command, expected, index)
                    print(f"M03 FMA-14 {label}: 1 inherited contrast, 1 reset control, 2 nested children")
                    continue
                else:
                    reset = ("Remove-Item Env:M03_VALUE -ErrorAction Stop; "
                             "Remove-Item Env:M03_LOCAL -ErrorAction Stop; ")
                    body = ("if (Test-Path Env:M03_VALUE) { 'inherited' } else { 'unset' }; "
                            "$M03_LOCAL = 'local'; $env:M03_SHARED = 'child'; "
                            "& $env:M03_SHELL -NoProfile -NonInteractive -Command "
                            "'$env:PSModulePath = $env:M03_MODULES; "
                            "Write-Output $env:M03_SHARED; Write-Output (Test-Path Env:M03_LOCAL)'")
                    records = (("inherited", "child", "True"), ("unset", "child", "False"))
                for index, command in enumerate((body, reset + body), 1):
                    marker_probe(root, label, executable, smoke, env, command, records[index - 1], index)
                print(f"M03 FMA-14 {label}: 1 inherited contrast, 1 reset control, 2 nested children")


    def test_native_path_resolution(self):
        # Inspect actual lookup, without executing Markdown or printing paths.
        for label, smoke, _ in cases(sys.platform):
            executable = Path(shutil.which(smoke[0])).resolve(strict=True)
            with tempfile.TemporaryDirectory() as folder:
                root = Path(folder).resolve()
                prepare(root, label)
                for step in fixed_cases(label)["path-variable"]:
                    env = child_environment(root, label, executable, step,
                                            os.environ.get("SystemRoot") if sys.platform == "win32" else None)
                    order = ("second", "first") if step.reverse else ("first", "second")
                    name = "m03-probe" if label in ("Bash", "Zsh") else "m03-probe.cmd"
                    expected = [root / order[0] / name]
                    options = {}
                    if label == "CMD":
                        command = '"%SystemRoot%\\System32\\where.exe" m03-probe.cmd'
                        argv = '"' + str(executable) + '" /d /s /c "' + command + '"'
                        options["executable"] = str(executable)
                        expected.append(root / order[1] / name)
                    elif label in ("Bash", "Zsh"):
                        argv = [str(executable), *smoke[1:-1], "command -v m03-probe"]
                    else:
                        command = ("[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false); "
                                   "$c = Get-Command m03-probe.cmd -ErrorAction Stop; "
                                   "if ($c.CommandType -ne 'Application') { exit 1 }; $c.Path")
                        argv = [str(executable), *smoke[1:-1], PS_SETUP + command]
                    require_state(root, label)
                    try:
                        got = subprocess.run(argv, cwd=root / "work", env=env,
                                             stdin=subprocess.DEVNULL, capture_output=True,
                                             timeout=PS_TIMEOUT if label in ("Windows PowerShell", "PowerShell 7") else DEFAULT_TIMEOUT,
                                             **options)
                    except (OSError, subprocess.TimeoutExpired):
                        raise RuntimeError("M03 fixed lookup launch failed") from None
                    finally:
                        require_state(root, label)
                    self.assertEqual(got.returncode, 0)
                    self.assertTrue(got.stderr == b"", "lookup emitted unexpected stderr")
                    # CI lab paths are ASCII; decode Windows output using the
                    # active OEM code page when available, POSIX filesystem otherwise.
                    if label == "CMD":
                        import ctypes
                        encoding = "cp" + str(ctypes.windll.kernel32.GetOEMCP())
                    elif label in ("Windows PowerShell", "PowerShell 7"):
                        encoding = "utf-8"
                    else:
                        encoding = sys.getfilesystemencoding()
                    actual = got.stdout.decode(encoding).splitlines()
                    normalize = lambda p: os.path.normcase(os.path.normpath(str(p)))
                    self.assertTrue([normalize(p) for p in actual] ==
                                    [normalize(p) for p in expected], "unexpected lookup candidates")
                print(f"M03 FMA-15 {label}: 2 native lookup orders")

    def test_documentary_lab_preconditions(self):
        root = Path(__file__).resolve().parents[1]
        expected = {
            "environment": ('unset M03_VALUE', 'set "M03_VALUE="',
                            'if (Test-Path Env:M03_VALUE) { Remove-Item Env:M03_VALUE -ErrorAction Stop }',
                            'test "${M03_VALUE+x}" != x', 'Test-Path Env:M03_VALUE'),
            "variable-scope": ('unset M03_LOCAL M03_SHARED', 'set "M03_LOCAL="',
                               'set "M03_SHARED="',
                               'if (Test-Path Env:M03_LOCAL) { Remove-Item Env:M03_LOCAL -ErrorAction Stop }',
                               'test "${M03_LOCAL+x}" != x'),
            "profiles": ('unset M03_PROFILE', 'set "M03_PROFILE="',
                         'if (Test-Path Env:M03_PROFILE) { Remove-Item Env:M03_PROFILE -ErrorAction Stop }',
                         'test "${M03_PROFILE+x}" != x'),
            "path-variable": ('#!/bin/sh', 'echo first', 'echo second', '@echo off',
                              'chmod u+x first/m03-probe second/m03-probe',
                              'export PATH="$M03_LAB/first:$M03_LAB/second"',
                              'export PATH="$M03_LAB/second:$M03_LAB/first"',
                              'set "PATH=%M03_LAB%\\first;%M03_LAB%\\second"',
                              'set "PATH=%M03_LAB%\\second;%M03_LAB%\\first"',
                              '$env:Path = "$M03_LAB\\first;$M03_LAB\\second;$env:SystemRoot\\System32"',
                              '$env:Path = "$M03_LAB\\second;$M03_LAB\\first;$env:SystemRoot\\System32"',
                              'test "$(command -v m03-probe)" = "$M03_LAB/first/m03-probe"',
                              '"%SystemRoot%\\System32\\where.exe" m03-probe.cmd',
                              "$c = Get-Command m03-probe.cmd -ErrorAction Stop",
                              '$c.CommandType -eq \'Application\' -and $c.Path -eq "$M03_LAB\\first\\m03-probe.cmd"'),
        }
        def includes(data, tokens):
            snippets = set(re.findall(rb"\x60([^\x60\r\n]+)\x60", data))
            return all(token.encode("ascii") in snippets for token in tokens)
        for lesson, tokens in expected.items():
            for suffix in ("", ".pt-BR", ".es"):
                path = root / "modules" / "m03" / lesson / ("README" + suffix + ".md")
                data = path.read_bytes()
                self.assertTrue(includes(data, tokens), str(path))
                removed = data.replace(b"\x60" + tokens[0].encode("ascii") + b"\x60", b"")
                self.assertFalse(includes(removed, tokens), str(path))


    def test_cmd_marker_transport_exact(self):
        executable = r"C:\Program Files\Fixed CMD\cmd.exe"
        for legacy in (False, True):
            for command, records in cmd_marker_cases(legacy):
                prefix = " /d /s /c " if legacy else " /d /v:off /s /c "
                self.assertEqual(cmd_marker_transport(executable, command, legacy),
                                 '"' + executable + '"' + prefix + '"' + command + '"')
                self.assertTrue(records)
                with self.assertRaises(ValueError):
                    cmd_marker_transport(executable, command + " ", legacy)
                for invalid in ('bad"path', "bad\npath", "bad\rpath", "bad\0path", ""):
                    with self.assertRaises(ValueError):
                        cmd_marker_transport(invalid, command, legacy)
        for command, records in cmd_marker_cases():
            self.assertIn(' /d /v:off /s /c "set M03_SHARED&&if defined M03_LOCAL', command)
            self.assertEqual(records[1], "M03_SHARED=child")
            self.assertNotIn(" &", command)
            self.assertNotIn("& ", command)

    def test_marker_diagnostic_preserves_strict_oracle(self):
        from contextlib import redirect_stdout
        from io import StringIO
        for label in LABELS:
            records = ("unset", "M03_SHARED=child", "unset")
            good = b"unset\nM03_SHARED=child\nunset\n"
            self.assertEqual(marker_stream_flags(label, records, result(good)),
                             (0, True, True, False))
            verify_result(label, Step("fixed", records), result(good))
            negatives = (
                (result(b"unset \nM03_SHARED=child\nunset\n"), (0, False, True, True)),
                (result(b"unset\nunset\n"), (0, False, True, False)),
                (result(b"unset\nM03_SHARED=wrong\nunset\n"), (0, False, True, False)),
                (result(good, b"fictional-private-error"), (0, True, False, False)),
                (result(good, code=1), (1, True, True, False)),
                (result(b"fictional-private-output"), (0, False, True, False)),
            )
            for bad, flags in negatives:
                self.assertEqual(marker_stream_flags(label, records, bad), flags)
                with self.assertRaises(RuntimeError):
                    verify_result(label, Step("fixed", records), bad)
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root, "Bash")
            step = fixed_cases("Bash")["environment"][1]
            log = StringIO()
            with patch("subprocess.run", return_value=result(b"fictional-private-output",
                                                              b"fictional-private-error")), redirect_stdout(log):
                with self.assertRaises(RuntimeError):
                    marker_probe(root, "Bash", "/bin/bash",
                                 ["bash", "--noprofile", "--norc", "-c", "fixed"],
                                 {}, step.command, step.records, 1)
            self.assertIn("case=1: status=0; stdout_match=False; stderr_empty=False", log.getvalue())
            self.assertNotIn("fictional-private", log.getvalue())
            self.assertNotIn(str(root), log.getvalue())

    def test_native_cmd_legacy_marker_diagnostic(self):
        if sys.platform != "win32":
            return
        label, smoke, _ = cases(sys.platform)[0]
        self.assertEqual(label, "CMD")
        executable = Path(shutil.which(smoke[0])).resolve(strict=True)
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            prepare(root, label)
            env = child_environment(root, label, executable,
                                    fixed_cases(label)["environment"][1],
                                    os.environ.get("SystemRoot"))
            env.update({"M03_VALUE": "fictional-inherited", "M03_LOCAL": "fictional-inherited"})
            # Exact previous commands and environment. A mismatch here is
            # historical diagnostic evidence, not a waived acceptance check.
            # The separate acceptance method must still pass both new cases.
            for index, (command, expected) in enumerate(cmd_marker_cases(legacy=True), 1):
                marker_probe(root, label, executable, smoke, env, command, expected, index,
                             legacy=True)
            print("M03 RC05-02 CMD: 2 legacy diagnostic invocations (non-acceptance)", flush=True)



if __name__ == "__main__":
    unittest.main()
