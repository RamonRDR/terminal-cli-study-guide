"""Fixed M03 cases in disposable child environments; never run learner Markdown."""
from dataclasses import dataclass
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile
import time

from scripts.shell_smoke import cases

CASE_NAMES = ("environment", "path-variable", "variable-scope", "profiles",
              "aliases", "shell-history", "environment-diagnostics")
LABELS = ("Bash", "Zsh", "CMD", "Windows PowerShell", "PowerShell 7")
MARKERS = {"M03_VALUE": ("fictional",), "M03_SETTING": ("alpha", "beta")}
POWERSHELL = ("Windows PowerShell", "PowerShell 7")
PS_SETUP = "$ErrorActionPreference = 'Stop'; $env:PSModulePath = $env:M03_MODULES; "
PS_TIMEOUT = 40
DEFAULT_TIMEOUT = 20
RUNTIME_DIRS = ("home", "tmp", "appdata", "localappdata", "cache", "config", "data")


@dataclass(frozen=True)
class Step:
    command: str
    records: tuple
    marker: tuple = ()
    reverse: bool = False


def startup_cases(label):
    """Two additional probes per PowerShell runtime, outside curricular counts."""
    if label not in POWERSHELL:
        return ()
    major = "5" if label == "Windows PowerShell" else "7"
    return (
        Step("$PSVersionTable.PSVersion.Major.ToString()", (major,)),
        Step("if (Test-Path Env:M03_VALUE) { 'provider-ok' } else { 'provider-missing' }",
             ("provider-ok",), ("M03_VALUE", "fictional")),
    )


def fixed_cases(label):
    if label in ("Bash", "Zsh"):
        read = lambda name: "printf '%s\\n' \"${" + name + "-unset}\""
        # Child command is a fixed literal; parent local variable is not exported.
        flags = "--noprofile --norc" if label == "Bash" else "-f"
        child = ("M03_LOCAL=local; export M03_SHARED=child; "
                 '"$M03_SHELL" ' + flags +
                 " -c 'printf \"%s\\n\" \"${M03_SHARED-unset}|${M03_LOCAL-unset}\"'")
        return {
            "environment": (Step(read("M03_VALUE"), ("fictional",), ("M03_VALUE", "fictional")),
                            Step(read("M03_VALUE"), ("unset",))),
            "path-variable": (Step("m03-probe", ("first",)),
                              Step("m03-probe", ("second",), reverse=True)),
            "variable-scope": (Step(child, ("child|unset",)),
                               Step(read("M03_SHARED"), ("unset",))),
            "profiles": (Step(read("M03_PROFILE"), ("unset",)),
                         Step("IFS= read -r line < profile.txt; printf '%s\\n' \"$line\"",
                              ("M03_PROFILE=loaded",))),
            "aliases": (Step("alias m03alias='printf alias-marker'; alias m03alias >/dev/null && printf '%s\\n' alias",
                             ("alias",)),
                        Step("m03func() { printf '%s\\n' function-marker; }; m03func",
                             ("function-marker",))),
            "shell-history": (Step("while IFS= read -r line; do printf '%s\\n' \"$line\"; done < history.txt",
                                   ("echo m03-fictional", "echo done")),
                              Step("{ IFS= read -r first; IFS= read -r last; printf '%s\\n' \"$last\"; } < history.txt",
                                   ("echo done",))),
            "environment-diagnostics": (Step(read("M03_SETTING"), ("alpha",), ("M03_SETTING", "alpha")),
                                        Step(read("M03_SETTING"), ("beta",), ("M03_SETTING", "beta"))),
        }
    if label == "CMD":
        read = lambda name: "if defined " + name + " (echo %" + name + "%) else echo unset"
        return {
            "environment": (Step(read("M03_VALUE"), ("fictional",), ("M03_VALUE", "fictional")),
                            Step(read("M03_VALUE"), ("unset",))),
            "path-variable": (Step("m03-probe.cmd", ("first",)),
                              Step("m03-probe.cmd", ("second",), reverse=True)),
            "variable-scope": (Step('set M03_SHARED=child&& "%M03_SHELL%" /d /c set M03_SHARED',
                                    ("M03_SHARED=child",)),
                               Step(read("M03_SHARED"), ("unset",))),
            "profiles": (Step(read("M03_PROFILE"), ("unset",)),
                         Step("type profile.txt", ("M03_PROFILE=loaded",))),
            "aliases": (Step("echo internal-marker", ("internal-marker",)),
                        Step("m03-probe.cmd", ("first",))),
            "shell-history": (Step("type history.txt", ("echo m03-fictional", "echo done")),
                              Step('for /f "skip=1 tokens=*" %I in (history.txt) do @echo %I',
                                   ("echo done",))),
            "environment-diagnostics": (Step(read("M03_SETTING"), ("alpha",), ("M03_SETTING", "alpha")),
                                        Step(read("M03_SETTING"), ("beta",), ("M03_SETTING", "beta"))),
        }
    if label in ("Windows PowerShell", "PowerShell 7"):
        read = lambda name: ("if (Test-Path Env:" + name + ") { $env:" + name + " } else { 'unset' }")
        child = ("$M03_LOCAL = 'local'; $env:M03_SHARED = 'child'; "
                 "& $env:M03_SHELL -NoProfile -NonInteractive -Command "
                 "'$env:PSModulePath = $env:M03_MODULES; $ErrorActionPreference = ''Stop''; "
                 "Write-Output $env:M03_SHARED; Write-Output (Test-Path Env:M03_LOCAL)'")
        return {
            "environment": (Step(read("M03_VALUE"), ("fictional",), ("M03_VALUE", "fictional")),
                            Step(read("M03_VALUE"), ("unset",))),
            "path-variable": (Step("& 'm03-probe.cmd'", ("first",)),
                              Step("& 'm03-probe.cmd'", ("second",), reverse=True)),
            "variable-scope": (Step(child, ("child", "False")),
                               Step(read("M03_SHARED"), ("unset",))),
            "profiles": (Step(read("M03_PROFILE"), ("unset",)),
                         Step("Get-Content -LiteralPath profile.txt", ("M03_PROFILE=loaded",))),
            "aliases": (Step("Set-Alias -Name m03alias -Value Write-Output -Scope Local; "
                             "(Get-Command m03alias).CommandType.ToString()", ("Alias",)),
                        Step("function m03func { 'function-marker' }; m03func", ("function-marker",))),
            "shell-history": (Step("Get-Content -LiteralPath history.txt", ("echo m03-fictional", "echo done")),
                              Step("Get-Content -LiteralPath history.txt | Select-Object -Last 1",
                                   ("echo done",))),
            "environment-diagnostics": (Step(read("M03_SETTING"), ("alpha",), ("M03_SETTING", "alpha")),
                                        Step(read("M03_SETTING"), ("beta",), ("M03_SETTING", "beta"))),
        }
    raise ValueError("unsupported shell")


def fixture(label):
    windows = label not in ("Bash", "Zsh")
    eol = b"\r\n" if windows else b"\n"
    name = "m03-probe.cmd" if windows else "m03-probe"
    files = {"work": {"profile.txt": b"M03_PROFILE=loaded" + eol,
                      "history.txt": eol.join((b"echo m03-fictional", b"echo done", b"")),
                      "sentinel.txt": b"fictional sentinel\n"}}
    for directory in ("first", "second"):
        payload = (b"@echo off\r\necho " + directory.encode("ascii") + b"\r\n"
                   if windows else b"#!/bin/sh\nprintf '%s\\n' " + directory.encode("ascii") + b"\n")
        files[directory] = {name: payload}
    return files


def plain(path, directory=False, single_link=True):
    info = path.lstat()
    expected = stat.S_ISDIR if directory else stat.S_ISREG
    if (not expected(info.st_mode) or path.is_symlink()
            or getattr(path, "is_junction", lambda: False)()
            or getattr(info, "st_file_attributes", 0) & 0x400
            or (not directory and single_link and getattr(info, "st_nlink", 0) != 1)):
        raise RuntimeError("unsafe fixture type or alias")


def require_runtime(root):
    """Check writable runtime paths without following or reading their leaves.

    Runtime files may vary in content. Inspect types and aliases, not bytes.
    No concurrent-adversary guarantee; check before and after each invocation.
    """
    plain(root, directory=True)
    for name in RUNTIME_DIRS:
        folder = root / name
        plain(folder, directory=True)
        # Walk only real directories. Reject any alias/reparse or special file
        # before descent, including runtime-generated cache and history leaves.
        pending = [folder]
        while pending:
            directory = pending.pop()
            for path in directory.iterdir():
                info = path.lstat()
                is_dir = stat.S_ISDIR(info.st_mode)
                plain(path, directory=is_dir)
                if is_dir:
                    pending.append(path)
    # The named writable leaves may be absent; existing directories at these
    # paths are invalid even though ordinary runtime subdirectories are allowed.
    for path in (root / "cache" / "ModuleAnalysisCache", root / "home" / "history"):
        try:
            plain(path)
        except FileNotFoundError:
            pass


def require_state(root, label):
    require_runtime(root)
    for name, files in fixture(label).items():
        folder = root / name
        plain(folder, directory=True)
        if {p.name for p in folder.iterdir()} != set(files):
            raise RuntimeError("unexpected fixture inventory")
        for filename, data in files.items():
            path = folder / filename
            plain(path)
            if path.read_bytes() != data:
                raise RuntimeError("unexpected fixture bytes")
            if (sys.platform != "win32" and name != "work" and label in ("Bash", "Zsh")
                    and not path.stat().st_mode & stat.S_IXUSR):
                raise RuntimeError("fixture executable bit missing")


def prepare(root, label):
    plain(root, directory=True)
    if any(root.iterdir()):
        raise RuntimeError("nonempty disposable root")
    for name in RUNTIME_DIRS:
        (root / name).mkdir()
    for directory, files in fixture(label).items():
        folder = root / directory
        folder.mkdir()
        for name, data in files.items():
            path = folder / name
            path.write_bytes(data)
            if sys.platform != "win32" and directory != "work" and label in ("Bash", "Zsh"):
                path.chmod(0o700)
    require_state(root, label)


def child_environment(root, label, executable, step, system_root=None):
    if label not in LABELS or not (step in startup_cases(label) or any(
            step == candidate for steps in fixed_cases(label).values() for candidate in steps)):
        raise ValueError("not a fixed M03 step")
    # Do not copy or enumerate os.environ; only the caller's required Windows
    # system path is accepted. Every other value is constructed explicitly.
    require_runtime(root)
    for name in ("first", "second"):
        plain(root / name, directory=True)
    first, second = ("second", "first") if step.reverse else ("first", "second")
    windows = label not in ("Bash", "Zsh")
    separator = ";" if windows else ":"
    env = {"PATH": separator.join(str(root / x) for x in (first, second)),
           "HOME": str(root / "home"), "ZDOTDIR": str(root / "home"),
           "HISTFILE": str(root / "home" / "history"), "TMPDIR": str(root / "tmp"),
           "TMP": str(root / "tmp"), "TEMP": str(root / "tmp"),
           "XDG_CACHE_HOME": str(root / "cache"), "XDG_CONFIG_HOME": str(root / "config"),
           "XDG_DATA_HOME": str(root / "data"), "M03_SHELL": str(executable)}
    if windows:
        if not system_root or not Path(system_root).is_absolute():
            raise ValueError("missing Windows system root")
        base = Path(system_root)
        cmd = base / "System32" / "cmd.exe"
        if not cmd.is_file():
            raise ValueError("missing system CMD")
        env.update({"SystemRoot": str(base), "WINDIR": str(base),
                    "ComSpec": str(cmd), "PATHEXT": ".COM;.EXE;.BAT;.CMD",
                    "USERPROFILE": str(root / "home"),
                    "APPDATA": str(root / "appdata"), "LOCALAPPDATA": str(root / "localappdata"),
                    "HOMEDRIVE": root.drive, "HOMEPATH": str(root / "home")[len(root.drive):]})
        if label in POWERSHELL:
            # Derive runtime paths from the already resolved executable and
            # SystemRoot, not host PATH or host PSModulePath.
            runtime = Path(executable).parent
            modules = runtime / "Modules"
            plain(modules, directory=True)
            for name in ("Microsoft.PowerShell.Management", "Microsoft.PowerShell.Utility"):
                module = modules / name
                plain(module, directory=True)
                plain(module / (name + ".psd1"), single_link=False)
            system = base / "System32"
            if not system.is_dir():
                raise ValueError("missing Windows system directory")
            env["PATH"] += ";" + str(system)
            # Explicit startup path, then reset after startup (some PS versions
            # prepend default paths). Limit command-time discovery to PSHOME.
            env.update({"PSModulePath": str(modules), "M03_MODULES": str(modules),
                        "PSModuleAnalysisCachePath": str(root / "cache" / "ModuleAnalysisCache"),
                        "POWERSHELL_TELEMETRY_OPTOUT": "1", "POWERSHELL_UPDATECHECK": "Off"})
    else:
        env["LC_ALL"] = "C"
    if step.marker:
        key, value = step.marker
        if key not in MARKERS or value not in MARKERS[key]:
            raise ValueError("invalid fictional marker")
        env[key] = value
    return env


def verify_result(label, step, result):
    expected = [b"".join(x.encode("ascii") + b"\n" for x in step.records)]
    if label not in ("Bash", "Zsh"):
        expected.append(b"".join(x.encode("ascii") + b"\r\n" for x in step.records))
    if result.returncode != 0 or result.stderr != b"" or result.stdout not in expected:
        # Never dump raw unexpected output; system startup could emit private data.
        raise RuntimeError("M03 unexpected status or stream records")


def invoke(root, label, executable, prefix, step, system_root=None):
    expected_prefix = {
        "Bash": ("--noprofile", "--norc", "-c"), "Zsh": ("-f", "-c"),
        "CMD": ("/d", "/c"), "Windows PowerShell": ("-NoProfile", "-NonInteractive", "-Command"),
        "PowerShell 7": ("-NoProfile", "-NonInteractive", "-Command"),
    }
    if label not in expected_prefix or tuple(prefix) != expected_prefix[label]:
        raise ValueError("invalid fixed shell prefix")
    env = child_environment(root, label, executable, step, system_root)
    command = step.command
    options = {}
    if label == "CMD":
        if any(c in str(executable) for c in ('"', "\r", "\n", "\0")):
            raise ValueError("invalid executable path")
        argv = '"' + str(executable) + '" /d /s /c "' + command + '"'
        options["executable"] = str(executable)
    else:
        if label in ("Windows PowerShell", "PowerShell 7"):
            command = PS_SETUP + command
        argv = [str(executable), *prefix, command]
    timeout = PS_TIMEOUT if label in POWERSHELL else DEFAULT_TIMEOUT
    # Never propagate TimeoutExpired/CalledProcessError with raw argv/output.
    try:
        return subprocess.run(argv, cwd=root / "work", env=env, stdin=subprocess.DEVNULL,
                              capture_output=True, timeout=timeout, **options)
    except subprocess.TimeoutExpired:
        raise RuntimeError("M03 subprocess timeout after " + str(timeout) + " seconds") from None
    except OSError:
        raise RuntimeError("M03 subprocess launch failed") from None


def checked_step(root, label, executable, prefix, name, index, step, system_root=None):
    started = time.monotonic()
    print(f"M03 {label} {name} step={index}: START", flush=True)
    try:
        require_state(root, label)
        try:
            result = invoke(root, label, executable, prefix, step, system_root)
        finally:
            # Even a failed or timed-out process must not leave unsafe state.
            require_state(root, label)
        verify_result(label, step, result)
    except (OSError, ValueError, RuntimeError) as error:
        # Classification is fixed; exception text can contain private paths.
        reason = ("timeout" if str(error).startswith("M03 subprocess timeout")
                  else "validation-or-launch")
        raise RuntimeError(f"M03 {label} {name} step={index}: {reason}") from None
    print(f"M03 {label} {name} step={index}: VERIFIED elapsed={time.monotonic()-started:.3f}s",
          flush=True)


def run_group(root, label, executable, prefix, name, system_root=None):
    for index, step in enumerate(fixed_cases(label)[name], 1):
        checked_step(root, label, executable, prefix, name, index, step, system_root)
        # Only fixed expected markers are logged after equality verification.
        print(f"M03 {label} {name} command={index}; code=0; records={step.records!r}")
    print(f"M03 {label} {name}: PASS")


def run():
    for label, smoke, _ in cases(sys.platform):
        located = shutil.which(smoke[0])
        if located is None:
            raise RuntimeError("required shell missing: " + label)
        executable = Path(located).resolve(strict=True)
        system_root = os.environ.get("SystemRoot") if sys.platform == "win32" else None
        if label in POWERSHELL:
            with tempfile.TemporaryDirectory(prefix="terminal-cli-m03-startup-") as folder:
                root = Path(folder).resolve(strict=True)
                prepare(root, label)
                for index, step in enumerate(startup_cases(label), 1):
                    checked_step(root, label, executable, smoke[1:-1], "startup-probe",
                                 index, step, system_root)
                    print(f"M03 {label} startup-probe={index}: PASS", flush=True)
        for name in CASE_NAMES:
            with tempfile.TemporaryDirectory(prefix="terminal-cli-m03-") as folder:
                root = Path(folder).resolve(strict=True)
                prepare(root, label)
                run_group(root, label, executable, smoke[1:-1], name, system_root)
    print("Only fixed M03 cases tested; no interactive history/profile or universal compatibility claim.")


if __name__ == "__main__":
    run()
