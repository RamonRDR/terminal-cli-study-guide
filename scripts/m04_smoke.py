"""Fixed M04 cases; never execute learner Markdown or accept external targets.

The supervisor owns all children and sockets. CMD termination uses the
approved retained Windows child handle, never taskkill. No concurrent-adversary sandbox.
"""
from contextlib import contextmanager
import csv
import io
import ipaddress
import os
from pathlib import Path
import re
import secrets
import shutil
import signal
import socket
import stat
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass

from scripts.shell_smoke import cases
from scripts.m03_smoke import plain, RUNTIME_DIRS

NAMES = ("processes", "jobs", "stop-process", "permissions", "identity",
         "system-info", "network-diagnostics", "error-diagnostics", "troubleshooting")
POSIX = ("Bash", "Zsh")
PS = ("Windows PowerShell", "PowerShell 7")
LABELS = (*POSIX, "CMD", *PS)
MAX_OUTPUT = 65536
SHELL_TIMEOUT = 40
WORKER_LIFE = 55
READY_TIMEOUT = 8
NOTE = b"abc"
NETWORK = b"loopback|127.0.0.1|LISTEN\nnon-loopback|192.0.2.10|LISTEN\n"
ACCESS = b"category=access-denied|fictional=true\n"
SENTINEL = b"external fictional sentinel\n"
PAYLOAD = b"m04-loopback"
ABSENT = "m04-absent-7b0f5c29"
HOLD_CMD = "HOLD M04-01: CMD taskkill cannot bind the operation to a retained process handle"

class Hold(RuntimeError):
    pass


class GuardError(RuntimeError):
    """Fixed internal diagnostic category, never raw platform output."""


def require(condition, category):
    if not condition:
        raise GuardError(category)


def identity(path, directory=False):
    plain(path, directory=directory)
    info = path.lstat()
    require(info.st_ino != 0, "missing stable fixture identity")
    return info.st_dev, info.st_ino


def exclusive(path, data):
    with path.open("xb") as out:
        out.write(data)


def mode(path):
    return stat.S_IMODE(path.lstat().st_mode)


def readonly(path):
    return bool(getattr(path.lstat(), "st_file_attributes", 0) & 1)


def inventory_entry_kind(path):
    """Metadata only; never follow, traverse or read an unexpected entry."""
    try:
        info = path.lstat()
    except OSError:
        return "unavailable"
    if stat.S_ISLNK(info.st_mode):
        return "symlink"
    if getattr(info, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400):
        return "reparse"
    if stat.S_ISDIR(info.st_mode):
        return "directory"
    if stat.S_ISREG(info.st_mode):
        return "regular" if info.st_nlink == 1 else "linked-regular"
    return "special"


class Lab:
    """Fresh outer root and fixed inventory; inspect types before reading.

    On unsafe replacement, do not traverse or automatically remove the tree.
    Runtime cache leaves may vary, but all must be ordinary, single-link files.
    """
    def __init__(self):
        self.outer = Path(tempfile.mkdtemp(prefix="terminal-cli-m04-")).resolve(strict=True)
        self.root = self.outer / "lab"
        self.root.mkdir()
        self.work = self.root / "work"
        self.work.mkdir()
        self.dirs = {p: identity(p, True) for p in (self.outer, self.root, self.work)}
        for name in RUNTIME_DIRS:
            p = self.root / name
            p.mkdir()
            self.dirs[p] = identity(p, True)
        self.sentinel = self.outer / "sentinel.txt"
        exclusive(self.sentinel, SENTINEL)
        self.sentinel_id = identity(self.sentinel)
        self.files = {}
        self.expected_mode = {}
        self.serial = 0
        note = self.add("note.txt", NOTE)
        if os.name != "nt":
            with note.open("rb") as file:
                info = os.fstat(file.fileno())
                require((info.st_dev, info.st_ino) == self.files["note.txt"][0]
                        and info.st_nlink == 1, "initial fixture descriptor mismatch")
                os.fchmod(file.fileno(), 0o600)
        self.expected_mode["note.txt"] = readonly(note) if os.name == "nt" else mode(note)
        self.add("network.txt", NETWORK)
        self.add("access.txt", ACCESS)
        self.check()

    def prepare_home_documents(self):
        """Create a fixed diagnostic fixture before any child is started."""
        self.check()
        path = self.root / "home" / "Documents"
        require(path not in self.dirs, "duplicate documents fixture")
        path.mkdir(exist_ok=False)
        self.dirs[path] = identity(path, True)
        self.check()

    def add(self, name, data):
        require(re.fullmatch(r"[a-z0-9-]+\.(txt|cmd)", name) is not None
                and name not in self.files, "invalid fixture creation")
        for p, expected in self.dirs.items():
            require(identity(p, True) == expected, "directory replaced")
        p = self.work / name
        exclusive(p, data)
        self.files[name] = (identity(p), data)
        return p

    def check(self, pending=(), note_fd=None):
        require(note_fd is None or (os.name != "nt" and type(note_fd) is int),
                "invalid descriptor guard")
        for p, expected in self.dirs.items():
            require(identity(p, True) == expected, "directory replaced")
        require({p.name for p in self.outer.iterdir()} == {"lab", "sentinel.txt"},
                "outer inventory mismatch")
        require(identity(self.sentinel) == self.sentinel_id
                and self.sentinel.lstat().st_size == len(SENTINEL)
                and self.sentinel.read_bytes() == SENTINEL, "external sentinel changed")
        require({p.name for p in self.root.iterdir()} == {"work", *RUNTIME_DIRS},
                "root inventory mismatch")
        actual = {p.name for p in self.work.iterdir()}
        expected = set(self.files)
        allowed = expected | set(pending)
        if not expected <= actual <= allowed:
            # Report only counts and finite suffix classes, never actual names.
            extra = actual - allowed
            kinds = ("ps1", "psm1", "psd1", "tmp", "xml", "clixml", "log", "txt", "cmd")
            counts = {kind: sum(name.lower().endswith("." + kind) for name in extra)
                      for kind in kinds}
            print("M04 diagnostic inventory "
                  f"missing={len(expected - actual)} extra={len(extra)} "
                  + " ".join(f"{kind}={counts[kind]}" for kind in kinds)
                  + f" other={len(extra) - sum(counts.values())}", flush=True)
            types = ("unavailable", "symlink", "reparse", "directory",
                     "regular", "linked-regular", "special")
            observed = [inventory_entry_kind(self.work / name) for name in extra]
            extensionless = sum(not Path(name).suffix for name in extra)
            print("M04 diagnostic inventory-types "
                  + " ".join(f"{kind}={observed.count(kind)}" for kind in types)
                  + f" extensionless={extensionless}", flush=True)
            fixed_names = ("Documents", "Microsoft", "WindowsPowerShell", "PowerShell")
            print("M04 diagnostic inventory-known "
                  + " ".join(f"{name.lower()}={int(any(x.casefold() == name.casefold() for x in extra))}"
                             for name in fixed_names), flush=True)
        require(expected <= actual <= allowed, "work inventory mismatch")
        for name, (expected, data) in self.files.items():
            p = self.work / name
            require(identity(p) == expected, "fixture replaced")
            require(p.lstat().st_size == len(data), "fixture size changed")
            if name == "note.txt" and note_fd is not None:
                info = os.fstat(note_fd)
                require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1
                        and (info.st_dev, info.st_ino) == expected
                        and mode(p) == 0o200 and os.pread(note_fd, len(data) + 1, 0) == data,
                        "unreadable fixture descriptor mismatch")
            else:
                require(p.read_bytes() == data, "fixture bytes changed")
        for name in actual - set(self.files):
            plain(self.work / name)
        for name in RUNTIME_DIRS:
            pending_dirs = [self.root / name]
            while pending_dirs:
                directory = pending_dirs.pop()
                plain(directory, directory=True)
                for p in directory.iterdir():
                    is_dir = stat.S_ISDIR(p.lstat().st_mode)
                    plain(p, directory=is_dir)
                    if is_dir:
                        pending_dirs.append(p)
        for name in ("cache/ModuleAnalysisCache", "home/history"):
            p = self.root / name
            if p.exists() or p.is_symlink():
                plain(p)

    def adopt_ready(self, nonce):
        self.check(("ready.txt",))
        p = self.work / "ready.txt"
        expected = nonce.encode("ascii")
        require(identity(p) and p.read_bytes() == expected, "worker readiness mismatch")
        self.files["ready.txt"] = (identity(p), expected)
        self.check()

    def close(self):
        self.check()
        for name, expected in self.expected_mode.items():
            p = self.work / name
            require((readonly(p) if os.name == "nt" else mode(p)) == expected,
                    "original metadata not restored")
        shutil.rmtree(self.outer)


@contextmanager
def laboratory():
    lab = Lab()
    try:
        yield lab
    finally:
        primary = sys.exc_info()[0] is not None
        try:
            lab.close()
        except Exception:
            print(f"M04 diagnostic cleanup phase=laboratory primary_exception={int(primary)}",
                  flush=True)
            raise


def verified_executable(path):
    p = Path(path)
    require(p.is_absolute(), "nonabsolute executable")
    p = p.resolve(strict=True)
    plain(p, single_link=False)
    require(not any(c in str(p) for c in '"\r\n\0'), "invalid executable path")
    return p


def system_root():
    raw = os.environ.get("SystemRoot", "")
    require(bool(raw) and Path(raw).is_absolute(), "missing Windows system root")
    p = Path(raw).resolve(strict=True)
    plain(p, directory=True)
    return p


def shell_runtime(label):
    require(label in LABELS, "unknown shell")
    if label in POSIX:
        require(os.name != "nt", "POSIX shell on Windows")
        return verified_executable("/bin/bash" if label == "Bash" else "/bin/zsh")
    root = system_root()
    if label == "CMD":
        return verified_executable(root / "System32/cmd.exe")
    if label == "Windows PowerShell":
        return verified_executable(root / "System32/WindowsPowerShell/v1.0/powershell.exe")
    # Required installed runner runtime, not learner PATH or arbitrary input.
    pf = os.environ.get("ProgramFiles", "")
    require(bool(pf) and Path(pf).is_absolute(), "missing ProgramFiles")
    return verified_executable(Path(pf) / "PowerShell/7/pwsh.exe")


def environment(lab, label, executable, note_fd=None):
    lab.check(note_fd=note_fd)
    root = lab.root
    env = {"HOME": str(root / "home"), "ZDOTDIR": str(root / "home"),
           "HISTFILE": str(root / "home/history"), "TMPDIR": str(root / "tmp"),
           "TMP": str(root / "tmp"), "TEMP": str(root / "tmp"),
           "XDG_CACHE_HOME": str(root / "cache"),
           "XDG_CONFIG_HOME": str(root / "config"), "XDG_DATA_HOME": str(root / "data"),
           "M04_SHELL": str(executable)}
    if label in POSIX:
        env.update(PATH="/usr/bin:/bin:/usr/sbin:/sbin", LC_ALL="C")
    else:
        base = system_root()
        system = base / "System32"
        cmd = verified_executable(system / "cmd.exe")
        env.update(SystemRoot=str(base), WINDIR=str(base), ComSpec=str(cmd),
                   PATH=str(system), PATHEXT=".COM;.EXE;.BAT;.CMD",
                   USERPROFILE=str(root / "home"), APPDATA=str(root / "appdata"),
                   LOCALAPPDATA=str(root / "localappdata"), HOMEDRIVE=root.drive,
                   HOMEPATH=str(root / "home")[len(root.drive):])
        if label in PS:
            modules = executable.parent / "Modules"
            plain(modules, directory=True)
            for name in ("Microsoft.PowerShell.Management", "Microsoft.PowerShell.Utility",
                         "Microsoft.PowerShell.Security"):
                plain(modules / name, directory=True)
                plain(modules / name / (name + ".psd1"), single_link=False)
            env.update(PSModulePath=str(modules), M04_MODULES=str(modules),
                       PSModuleAnalysisCachePath=str(root / "cache/ModuleAnalysisCache"),
                       POWERSHELL_TELEMETRY_OPTOUT="1", POWERSHELL_UPDATECHECK="Off")
    return env


def stop_owned(process):
    """Only callers' newly created Popen object; no externally supplied PID.

    POSIX Popen owns its direct child and reaping; Windows terminate uses its
    retained native handle. This is cleanup, not a CMD curricular taskkill PASS.
    """
    if process.poll() is None:
        process.terminate()
    try:
        process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        raise RuntimeError("owned child cleanup not confirmed") from None
    require(process.returncode is not None, "owned child still live")


def bounded(argv, cwd, env, timeout=SHELL_TIMEOUT):
    """Fixed caller argv; disk-backed private capture, sampled size bound.

    No raw stdout/stderr or argv in exceptions. No claims of a hostile-code
    resource sandbox: output size is sampled while the fixed command runs.
    """
    with tempfile.TemporaryFile(dir=cwd.parent / "tmp") as out, \
            tempfile.TemporaryFile(dir=cwd.parent / "tmp") as err:
        try:
            process = subprocess.Popen(argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                                       stdout=out, stderr=err)
        except OSError:
            raise RuntimeError("shell launch failed") from None
        deadline = time.monotonic() + timeout
        try:
            while process.poll() is None:
                require(time.monotonic() < deadline, "shell timeout")
                require(max(os.fstat(out.fileno()).st_size,
                            os.fstat(err.fileno()).st_size) <= MAX_OUTPUT,
                        "shell output limit")
                time.sleep(.02)
            require(max(os.fstat(out.fileno()).st_size,
                        os.fstat(err.fileno()).st_size) <= MAX_OUTPUT, "shell output limit")
            out.seek(0)
            err.seek(0)
            return subprocess.CompletedProcess([], process.returncode,
                                               out.read(MAX_OUTPUT + 1),
                                               err.read(MAX_OUTPUT + 1))
        finally:
            stop_owned(process)


def stream_shape(data):
    """Bounded, finite observations only; never print content, hashes or identifiers."""
    # bounded() has already enforced this limit for real operations.
    require(type(data) is bytes and len(data) <= MAX_OUTPUT, "diagnostic stream size")
    markers = (
        ("clixml", b"#< CLIXML"), ("progress", b'S="Progress"'),
        ("error", b'S="Error"'), ("warning", b'S="Warning"'),
        ("verbose", b'S="Verbose"'), ("debug", b'S="Debug"'),
        ("information", b'S="Information"'),
        ("job_readiness", b"job readiness"), ("job_identity", b"job identity"),
        ("job_incomplete", b"job incomplete"), ("job_output", b"job output mismatch"),
        ("job_not_removed", b"job not removed"), ("host_live", b"job host still live"),
        ("stop_unverified", b"stop not verified"),
        ("remoting_transport", b"PSRemotingTransportException"),
        ("access_denied", b"UnauthorizedAccess"),
        ("command_not_found", b"CommandNotFoundException"),
        ("file_not_found", b"FileNotFoundException"),
        ("preparing_modules", b"Preparing modules for first use"),
    )
    # Marker hits are hints, not a trusted parser or evidence of stream semantics.
    hints = ",".join(name for name, marker in markers
                     if marker.lower() in data.lower()) or "none"
    bom = ("utf8" if data.startswith(b"\xef\xbb\xbf") else
           "utf16le" if data.startswith(b"\xff\xfe") else
           "utf16be" if data.startswith(b"\xfe\xff") else "none")
    return (f"bytes={len(data)} lf={data.count(bytes((10,)))} "
            f"crlf={data.count(bytes((13, 10)))} nul={data.count(bytes((0,)))} "
            f"bom={bom} hints={hints}")


# Fixed failure-only categories shared by the PowerShell reporter and Python parser.
JOB_STAGES = ("create", "readiness", "readiness-deadline", "readiness-first-receive",
              "readiness-repeat-receive", "readiness-count", "readiness-sleep",
              "readiness-condition", "identity-record", "identity-handle",
              "wait-complete", "receive", "verify-output", "verify-stop-identity",
              "stop", "wait-stop", "verify-stop", "cleanup-stop",
              "cleanup-remove", "cleanup-verify", "cleanup-host-wait",
              "cleanup-host-dispose")
JOB_CATEGORIES = ("NotSpecified", "OpenError", "CloseError", "DeviceError",
                  "InvalidArgument", "InvalidData", "InvalidOperation", "InvalidResult",
                  "InvalidType", "MetadataError", "NotImplemented", "NotInstalled",
                  "ObjectNotFound", "OperationStopped", "OperationTimeout", "ParserError",
                  "PermissionDenied", "ResourceBusy", "ResourceExists",
                  "ResourceUnavailable", "ReadError", "WriteError", "SecurityError",
                  "ProtocolError", "ConnectionError", "AuthenticationError",
                  "LimitsExceeded", "QuotaExceeded", "NotEnabled", "FromStdErr")
JOB_KINDS = ("RuntimeException", "RemoteException", "PSInvalidOperationException",
             "InvalidOperationException", "PSRemotingTransportException",
             "PSRemotingDataStructureException", "InvalidJobStateException",
             "JobFailedException", "Win32Exception", "IOException",
             "DirectoryNotFoundException", "FileNotFoundException",
             "UnauthorizedAccessException", "CommandNotFoundException",
             "ItemNotFoundException", "ParameterBindingException",
             "ArgumentException", "PSArgumentException", "PSArgumentNullException",
             "PSArgumentOutOfRangeException", "ArgumentNullException",
             "ArgumentOutOfRangeException", "ParameterBindingValidationException",
             "ParameterBindingArgumentTransformationException", "RemotingErrorRecord",
             "NotSupportedException", "TimeoutException",
             "PipelineStoppedException", "ParentContainsErrorRecordException",
             "MethodInvocationException", "ActionPreferenceStopException")
JOB_IDS = ("CannotStartJob", "CannotStartJobInThisSession", "JobStartFailed",
           "StartJobFailed", "JobFailure", "JobStateFailed", "InvalidJobState",
           "InvalidJobStateException", "PSRemotingTransportException",
           "PSRemotingDataStructureException", "PSSessionOpenFailed",
           "PSSessionStateBroken", "RemoteException", "CommandNotFoundException",
           "CouldNotAutoloadMatchingModule", "Modules_ModuleNotFound",
           "PathNotFound", "ItemNotFound", "DirectoryNotFoundException",
           "FileNotFoundException", "UnauthorizedAccess", "AccessDenied",
           "Win32Exception", "InvalidOperation", "ArgumentException",
           "ParameterBindingException", "ParameterArgumentValidationError",
           "ArgumentNull", "ArgumentOutOfRange", "InvalidArgument",
           "AmbiguousParameterSet", "CannotConvertArgumentNoMessage",
           "ParameterArgumentValidationErrorNullNotAllowed", "InputObjectNotBound",
           "NamedParameterNotFound", "PositionalParameterNotFound",
           "ParameterArgumentTransformationError", "PSArgumentException",
           "PSArgumentNullException", "PSArgumentOutOfRangeException",
           "System.Management.Automation.PSArgumentException",
           "System.Management.Automation.PSArgumentNullException",
           "System.Management.Automation.PSArgumentOutOfRangeException",
           "System.ArgumentException", "System.ArgumentNullException",
           "NativeCommandError", "RuntimeException", "JobWithSpecifiedSessionNotFound",
           "JobWithSpecifiedNameNotFound", "JobWithSpecifiedIdNotFound")


JOB_ORIGINS = ("remote-metadata", "child-match", "parent-cmdlet", "undetermined")
JOB_COMMANDS = ("Receive-Job", "Start-Job", "Start-Sleep", "Set-Location",
                "Get-Process", "Wait-Job", "Stop-Job", "Remove-Job", "Get-Job")
JOB_STATES = ("NotStarted", "Running", "Completed", "Failed", "Stopped",
              "Blocked", "Suspended", "Suspending", "Stopping", "Disconnected",
              "AtBreakpoint", "absent", "multiple")


def ps51_job_reporter():
    """Emit finite classifications to stderr on failure only; rethrow at each caller."""
    def literals(values):
        return "@(" + ",".join("'" + value + "'" for value in values) + ")"
    return (
        "function Write-M04JobFailure { "
        "param([string]$stage, [System.Management.Automation.ErrorRecord]$failure); "
        "if ($stage -cnotin " + literals(JOB_STAGES) + ") { $stage = 'other' }; "
        "$category = [string]$failure.CategoryInfo.Category; "
        "if ($category -cnotin " + literals(JOB_CATEGORIES) + ") { $category = 'other' }; "
        "$kind = $failure.Exception.GetType().Name; "
        "if ($kind -cnotin " + literals(JOB_KINDS) + ") { $kind = 'other' }; "
        "$errorId = ([string]$failure.FullyQualifiedErrorId).Split(',')[0]; "
        "if ($errorId -cnotin " + literals(JOB_IDS) + ") { $errorId = 'other' }; "
        "[Console]::Error.WriteLine('M04-JOB-DIAG stage=' + $stage + "
        "' category=' + $category + ' kind=' + $kind + ' id=' + $errorId); "
        "try { $origin = 'undetermined'; $command = [string]$failure.InvocationInfo.MyCommand.Name; "
        "if ($command -cnotin " + literals(JOB_COMMANDS) + ") { $command = 'other' }; "
        "$parentState = 'absent'; $childState = 'absent'; "
        "if ($null -ne $j) { $parentState = [string]$j.State; "
        "if ($j.ChildJobs.Count -eq 1) { $childState = [string]$j.ChildJobs[0].State; "
        "$m04Seen = 0; foreach ($childError in $j.ChildJobs[0].Error) { "
        "$m04Seen++; if ($m04Seen -gt 8) { break }; "
        "if ($childError.FullyQualifiedErrorId -ceq $failure.FullyQualifiedErrorId "
        "-and $childError.CategoryInfo.Category -eq $failure.CategoryInfo.Category) "
        "{ $origin = 'child-match'; break } } } "
        "elseif ($j.ChildJobs.Count -gt 1) { $childState = 'multiple' } }; "
        "if ($origin -eq 'undetermined' -and "
        "$null -ne $failure.PSObject.Properties['PSComputerName']) "
        "{ $origin = 'remote-metadata' }; "
        "if ($origin -eq 'undetermined' -and $command -eq 'Receive-Job') "
        "{ $origin = 'parent-cmdlet' }; "
        "if ($parentState -cnotin " + literals(JOB_STATES) + ") { $parentState = 'other' }; "
        "if ($childState -cnotin " + literals(JOB_STATES) + ") { $childState = 'other' }; "
        "[Console]::Error.WriteLine('M04-JOB-CONTEXT origin=' + $origin + "
        "' command=' + $command + ' parent=' + $parentState + ' child=' + $childState) "
        "} catch { [Console]::Error.WriteLine('M04-JOB-CONTEXT origin=undetermined command=other parent=other child=other') } }; "
    )


def job_failure_diagnostics(data):
    """Parse only exact finite markers; never expose unrecognized stderr text."""
    require(type(data) is bytes and len(data) <= MAX_OUTPUT, "diagnostic stream size")
    reports = []
    invalid = 0
    overflow = 0
    for line in data.splitlines():
        if not line.startswith(b"M04-JOB-DIAG"):
            continue
        match = re.fullmatch(rb"M04-JOB-DIAG stage=([A-Za-z-]+) category=([A-Za-z]+) "
                             rb"kind=([A-Za-z]+) id=([A-Za-z_.]+)", line)
        if match is None:
            invalid += 1
            continue
        values = tuple(part.decode("ascii") for part in match.groups())
        if not all(value == "other" or value in allowed for value, allowed in zip(
                values, (JOB_STAGES, JOB_CATEGORIES, JOB_KINDS, JOB_IDS))):
            invalid += 1
            continue
        if len(reports) == 8:
            overflow += 1
        else:
            reports.append(values)
    return tuple(reports), invalid, overflow


def job_context_diagnostics(data):
    """Strict finite context markers; provenance classes are hints, not proof."""
    require(type(data) is bytes and len(data) <= MAX_OUTPUT, "diagnostic stream size")
    reports = []
    invalid = overflow = 0
    for line in data.splitlines():
        if not line.startswith(b"M04-JOB-CONTEXT"):
            continue
        match = re.fullmatch(rb"M04-JOB-CONTEXT origin=([A-Za-z-]+) command=([A-Za-z-]+) "
                             rb"parent=([A-Za-z]+) child=([A-Za-z]+)", line)
        if match is None:
            invalid += 1
            continue
        values = tuple(part.decode("ascii") for part in match.groups())
        if not all(value == "other" or value in allowed for value, allowed in zip(
                values, (JOB_ORIGINS, JOB_COMMANDS, JOB_STATES, JOB_STATES))):
            invalid += 1
            continue
        if len(reports) >= 8:
            overflow += 1
        else:
            reports.append(values)
    return tuple(reports), invalid, overflow


def records(label, result, expected):
    endings = (b"\n",) if label in POSIX else (b"\n", b"\r\n")
    allowed = [e.join(x.encode("ascii") for x in expected) + e for e in endings]
    matches = result.stdout in allowed
    if label == "Windows PowerShell" and not (result.returncode == 0 and not result.stderr and matches):
        print(f"M04 diagnostic exact oracle stdout_match={int(matches)} "
              f"stderr_empty={int(not result.stderr)} status_zero={int(result.returncode == 0)}",
              flush=True)
    require(result.returncode == 0 and not result.stderr and matches,
            "unexpected exact stream records")


def clean_output(result):
    require(result.returncode == 0 and not result.stderr and 0 < len(result.stdout) <= MAX_OUTPUT,
            "unexpected native stream or status")
    return result.stdout


def lines(result, label=None):
    data = clean_output(result)
    if label in POSIX:
        require(b"\r" not in data, "unexpected POSIX line ending")
    require(data.endswith(b"\n"), "missing final newline")
    if b"\r" in data:
        require(data.replace(b"\r\n", b"").find(b"\r") == -1
                and b"\n" not in data.replace(b"\r\n", b""), "mixed line endings")
        data = data.replace(b"\r\n", b"\n")
    return data[:-1].split(b"\n")


# Fixed commands, never learner input or interpolated executable script bodies.
# Each operation is selected by a fixed key; only the supervisor may inject
# a decimal PID, and only while it owns the ready child.
def command_table(label):
    if label in POSIX:
        inspect = 'ps -p "$M04_PID" -o pid=,ppid='
        return {
            "inspect": inspect,
            "foreground": "sleep 1 && printf '%s\\n' done",
            "background": "sleep 1 & child=$!; wait \"$child\" && printf '%s\\n' done",
            "cooperative": "printf '%s\\n' cooperative",
            "terminate": 'kill -TERM "$M04_PID" && printf \'%s\\n\' requested',
            "metadata": "stat -c '%a %h %d %i' note.txt" if sys.platform.startswith("linux")
                        else "stat -f '%Lp %l %d %i' note.txt",
            "restrict": "chmod u-w note.txt && printf '%s\\n' restricted",
            "restore": "chmod u+w note.txt && printf '%s\\n' restored",
            "uid": "id -u",
            "gid": "id -g",
            "os": "uname -s -m",
            "disk": "wc -c < note.txt; df -Pk .",
            "network-fixture": "cat network.txt",
            "listener": "ss -ltn" if sys.platform.startswith("linux") else "netstat -an -p tcp",
            "missing": "command -v " + ABSENT + " >/dev/null 2>&1; c=$?; "
                       "test \"$c\" -ne 0 && test ! -e missing.txt && printf '%s\\n' absent",
            "denial": "cat note.txt",
            "access-fiction": "cat access.txt; cat note.txt",
            "missing-note": "test ! -e ready-note.txt && printf '%s\\n' missing",
            "read-note": "test -f ready-note.txt && cat ready-note.txt",
            "contrast": "command -v " + ABSENT + " >/dev/null 2>&1; c=$?; "
                        "test \"$c\" -ne 0 && command -v printf >/dev/null && printf '%s\\n' resolved",
        }
    if label == "CMD":
        return {
            "inspect": 'tasklist.exe /fi "PID eq %M04_PID%" /fo csv /nh',
            "foreground": 'start "" /wait "%ComSpec%" /d /c exit 0\n'
                          'if not "%errorlevel%"=="0" exit /b 9\necho done',
            "cooperative": "echo cooperative",
            "metadata": "attrib.exe note.txt",
            "acl": "icacls.exe note.txt",
            "restrict": "attrib.exe +r note.txt\nif errorlevel 1 exit /b 9\necho restricted",
            "restore": "attrib.exe -r note.txt\nif errorlevel 1 exit /b 9\necho restored",
            "uid": "whoami.exe /user /fo csv /nh",
            "gid": "whoami.exe /groups /fo csv /nh",
            "os": "ver",
            "disk": "for %%I in (note.txt) do @echo %%~zI\ndir /-c note.txt",
            "network-fixture": "type network.txt",
            "listener": "netstat.exe -an -p tcp",
            "missing": "where.exe " + ABSENT + " >nul 2>&1\n"
                       'if not "%errorlevel%"=="1" exit /b 9\n'
                       "if exist missing.txt exit /b 9\necho absent",
            "access-fiction": "type access.txt\ntype note.txt",
            "missing-note": "if exist ready-note.txt exit /b 9\necho missing",
            "read-note": "if not exist ready-note.txt exit /b 9\ntype ready-note.txt",
            "contrast": "where.exe " + ABSENT + " >nul 2>&1\n"
                        'if not "%errorlevel%"=="1" exit /b 9\n'
                        'if not exist "%ComSpec%" exit /b 9\necho resolved',
        }
    if label in PS:
        # Ready output originates only from the new job object. Acquire the
        # process handle while it is live, then retain it until verified exit.
        # Stop-Job acts on that job object, never on the reported PID.
        diagnose = label == "Windows PowerShell"

        def stage(name):
            require(name in JOB_STAGES, "unknown job stage")
            return "$m04Stage = '" + name + "'; " if diagnose else ""

        reporter = ps51_job_reporter() if diagnose else ""
        failure = " catch { Write-M04JobFailure $m04Stage $_; throw }" if diagnose else ""
        # Stage reports are failure-only and never relax the native stream oracle.
        job_setup = (reporter + "$j = $null; $p = $null; try { " + stage("create") +
                     "$j = Start-Job -ScriptBlock { "
                     "$env:PSModulePath = $env:M04_MODULES; $ErrorActionPreference = 'Stop'; "
                     "'ready:' + $PID + '|' + (Get-Process -Id $PID).StartTime.ToFileTimeUtc(); "
                     "Start-Sleep -Seconds 6; 'done' }; " + stage("readiness") +
                     stage("readiness-deadline") +
                     "$deadline = [DateTime]::UtcNow.AddSeconds(12); " +
                     ("$m04FirstReceive = $true; " if diagnose else "") +
                     "$ready = @(); do { " +
                     (("if ($m04FirstReceive) { " + stage("readiness-first-receive") +
                       "$m04FirstReceive = $false } else { " + stage("readiness-repeat-receive") + "}; ")
                      if diagnose else "") +
                     "$ready = @(Receive-Job -Job $j -Keep -ErrorAction Stop); " +
                     stage("readiness-count") +
                     "if ($ready.Count -eq 0) { " + stage("readiness-sleep") +
                     "Start-Sleep -Milliseconds 50 } " +
                     ("; " + stage("readiness-condition") if diagnose else "") +
                     "} while ($ready.Count -eq 0 -and [DateTime]::UtcNow -lt $deadline); " +
                     stage("identity-record") +
                     "if ($ready.Count -ne 1 -or $ready[0] -notmatch '^ready:([1-9][0-9]*)[|]([1-9][0-9]*)$') "
                     "{ throw 'job readiness' }; $childId = [int]$Matches[1]; $childCreated = [long]$Matches[2]; "
                     "if ($childId -eq $PID -or $j.State -ne 'Running') { throw 'job identity' }; " +
                     stage("identity-handle") +
                     "$p = Get-Process -Id $childId -ErrorAction Stop; $null = $p.Handle; "
                     "$created = $p.StartTime; "
                     "if ($p.HasExited -or $p.Id -ne $childId -or $created.ToFileTimeUtc() -ne $childCreated) { $p.Dispose(); $p = $null; throw 'job host identity mismatch' }; ")
        job_cleanup = (" }" + failure + " finally { try { if ($null -ne $j) { " +
                       stage("cleanup-stop") +
                       "if ($j.State -notin @('Completed','Failed','Stopped')) "
                       "{ Stop-Job -Job $j -ErrorAction Stop }; " +
                       stage("cleanup-remove") +
                       "$jobId = $j.Id; Remove-Job -Job $j -ErrorAction Stop; " +
                       stage("cleanup-verify") +
                       "if (Get-Job -Id $jobId -ErrorAction SilentlyContinue) "
                       "{ throw 'job not removed' } } }" + failure +
                       " finally { if ($null -ne $p) { "
                       "try { " + stage("cleanup-host-wait") +
                       "if (-not $p.WaitForExit(5000)) { throw 'job host still live' } }" + failure +
                       " finally { " + stage("cleanup-host-dispose") +
                       ("try { $p.Dispose() }" + failure if diagnose else "$p.Dispose()") +
                       " } } } }")
        job = (job_setup + stage("wait-complete") + "$null = Wait-Job -Job $j -Timeout 15; "
               "if ($j.State -ne 'Completed') { throw 'job incomplete' }; " +
               stage("receive") + "$output = @(Receive-Job -Job $j -ErrorAction Stop); " +
               stage("verify-output") +
               "if ($output.Count -ne 2 -or $output[0] -ne ('ready:' + $childId + '|' + $childCreated) "
               "-or $output[1] -ne 'done') { throw 'job output mismatch' }; 'done'"
               + job_cleanup)
        stopped = (job_setup + stage("verify-stop-identity") +
                   "if ($p.HasExited -or $p.StartTime -ne $created "
                   "-or $j.State -ne 'Running') { throw 'job identity changed' }; " +
                   stage("stop") + "Stop-Job -Job $j -ErrorAction Stop; " +
                   stage("wait-stop") + "$null = Wait-Job -Job $j -Timeout 8; " +
                   stage("verify-stop") +
                   "if ($j.State -ne 'Stopped') { throw 'stop not verified' }; 'stopped'"
                   + job_cleanup)
        return {
            "inspect": "(Get-Process -Id ([int]$env:M04_PID) -ErrorAction Stop).Id",
            "foreground": "Start-Sleep -Seconds 1; 'done'",
            "background": job,
            "cooperative": "'cooperative'",
            "stop-job": stopped,
            "metadata": "(Get-Item -LiteralPath 'note.txt' -Force).IsReadOnly",
            "acl": "(Get-Acl -LiteralPath 'note.txt' -ErrorAction Stop).Sddl",
            "restrict": "& \"$env:SystemRoot\\System32\\attrib.exe\" +r note.txt; "
                        "if ($LASTEXITCODE -ne 0) { throw 'attribute' }; 'restricted'",
            "restore": "& \"$env:SystemRoot\\System32\\attrib.exe\" -r note.txt; "
                       "if ($LASTEXITCODE -ne 0) { throw 'attribute' }; 'restored'",
            "uid": "[System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value",
            "gid": "([System.Security.Principal.WindowsPrincipal]::new("
                   "[System.Security.Principal.WindowsIdentity]::GetCurrent())).IsInRole("
                   "[System.Security.Principal.WindowsBuiltInRole]::Administrator)",
            "os": "[Environment]::OSVersion.Version.ToString(); "
                  "[Environment]::Is64BitOperatingSystem",
            "disk": "(Get-Item -LiteralPath 'note.txt').Length; "
                    "$d = Get-PSDrive -Name (Get-Location).Drive.Name; "
                    "$d.Free; $d.Used",
            "network-fixture": "Get-Content -LiteralPath network.txt",
            "listener": "& \"$env:SystemRoot\\System32\\netstat.exe\" -an -p tcp; "
                        "if ($LASTEXITCODE -ne 0) { throw 'listener query' }",
            "missing": "try { $null = Get-Command '" + ABSENT + "' -ErrorAction Stop; "
                       "throw 'unexpected lookup' } catch [System.Management.Automation.CommandNotFoundException] "
                       "{ if (Test-Path -LiteralPath 'missing.txt') { throw 'unexpected path' }; 'absent' }",
            "access-fiction": "Get-Content -LiteralPath access.txt; Get-Content -LiteralPath note.txt",
            "missing-note": "if (Test-Path -LiteralPath 'ready-note.txt') { throw 'present' }; 'missing'",
            "read-note": "Get-Content -LiteralPath ready-note.txt",
            "contrast": "try { $null = Get-Command '" + ABSENT + "' -ErrorAction Stop; "
                        "throw 'unexpected lookup' } catch [System.Management.Automation.CommandNotFoundException] "
                        "{ $null = Get-Command Get-Content -ErrorAction Stop; 'resolved' }",
        }
    raise ValueError("unknown shell")


# Separate, fixed source for the maintenance worker. It owns no descendants,
# uses only its private working directory and expires even if parent fails.
WORKER = (
    "import os, pathlib, time, sys\n"
    "p=pathlib.Path('ready.txt')\n"
    "with p.open('xb') as f: f.write(os.environ['M04_NONCE'].encode('ascii'))\n"
    "deadline=time.monotonic()+55\n"
    "while time.monotonic()<deadline:\n"
    "    if pathlib.Path('stop.txt').is_file(): sys.exit(0)\n"
    "    time.sleep(.025)\n"
    "sys.exit(17)\n"
)


# M04-01: native Windows operations only on the handle of a direct child
# created by this supervisor. No OpenProcess, PID-targeted stop, or fallback.
WINDOWS_STOP_EXIT = 73
WAIT_SIGNALED = 0
WAIT_LIVE = 258
STILL_ACTIVE = 259


def _windows_handle_snapshot(handle):
    """Private identity/state query for an already retained child handle."""
    require(os.name == "nt" and not handle.closed, "Windows owned handle unavailable")
    import ctypes as c
    from ctypes import wintypes as w
    kernel = c.WinDLL("kernel32", use_last_error=True)
    kernel.GetProcessId.argtypes = [w.HANDLE]
    kernel.GetProcessId.restype = w.DWORD
    kernel.GetProcessTimes.argtypes = [w.HANDLE] + [c.POINTER(w.FILETIME)] * 4
    kernel.GetProcessTimes.restype = w.BOOL
    kernel.WaitForSingleObject.argtypes = [w.HANDLE, w.DWORD]
    kernel.WaitForSingleObject.restype = w.DWORD
    kernel.GetExitCodeProcess.argtypes = [w.HANDLE, c.POINTER(w.DWORD)]
    kernel.GetExitCodeProcess.restype = w.BOOL
    native = w.HANDLE(int(handle))
    pid = kernel.GetProcessId(native)
    created, exited, user, system = (w.FILETIME() for _ in range(4))
    require(pid > 0 and kernel.GetProcessTimes(native, c.byref(created),
            c.byref(exited), c.byref(system), c.byref(user)), "owned handle identity query failed")
    ticks = (created.dwHighDateTime << 32) | created.dwLowDateTime
    require(ticks > 0, "owned handle creation identity missing")
    state = kernel.WaitForSingleObject(native, 0)
    require(state in (WAIT_SIGNALED, WAIT_LIVE), "owned handle wait query failed")
    exit_code = w.DWORD()
    require(kernel.GetExitCodeProcess(native, c.byref(exit_code)), "owned handle exit query failed")
    return (int(handle), pid, ticks), state, exit_code.value


def _verify_windows_handle(expected, observed, state, exit_code):
    require(expected is not None and observed[0] == expected
            and observed[1] == state and observed[2] == exit_code,
            "owned Windows handle identity or state mismatch")


def _request_windows_stop(handle):
    """Private effect, called only after Worker validates its own live handle."""
    require(os.name == "nt" and not handle.closed, "Windows owned handle unavailable")
    import ctypes as c
    from ctypes import wintypes as w
    kernel = c.WinDLL("kernel32", use_last_error=True)
    kernel.TerminateProcess.argtypes = [w.HANDLE, w.UINT]
    kernel.TerminateProcess.restype = w.BOOL
    require(kernel.TerminateProcess(w.HANDLE(int(handle)), WINDOWS_STOP_EXIT),
            "owned Windows termination request failed")


class Worker:
    def __init__(self, lab, env, retain_windows_identity=False):
        require(type(retain_windows_identity) is bool and
                (not retain_windows_identity or os.name == "nt"),
                "invalid Windows handle supervision scope")
        self._retain_windows_identity = retain_windows_identity
        self._windows_handle = None
        self._windows_identity = None
        self.lab = lab
        self.nonce = secrets.token_hex(16)
        self._process = None
        self._pid = None
        self.ready = False
        self.env = dict(env, M04_NONCE=self.nonce)

    @property
    def process(self):
        return self._process

    def __enter__(self):
        require(self._process is None, "worker cannot be reused")
        self.lab.check()
        try:
            self._process = subprocess.Popen(
                [str(verified_executable(sys.executable)), "-I", "-S", "-B", "-c", WORKER],
                cwd=self.lab.work, env=self.env, stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            self._pid = self.process.pid
            if self._retain_windows_identity:
                # CPython Popen retains the original CreateProcess handle.
                # Bind it immediately, before the private readiness handshake.
                self._windows_handle = self.process._handle
                snapshot = _windows_handle_snapshot(self._windows_handle)
                require(snapshot[0][1] == self._pid and snapshot[0][0] == int(self._windows_handle),
                        "created child handle mismatch")
                _verify_windows_handle(snapshot[0], snapshot, WAIT_LIVE, STILL_ACTIVE)
                self._windows_identity = snapshot[0]
            deadline = time.monotonic() + READY_TIMEOUT
            while not (self.lab.work / "ready.txt").exists():
                require(self.process.poll() is None and time.monotonic() < deadline,
                        "owned worker readiness timeout")
                time.sleep(.02)
            # Wait for the small exclusive write, not a fixed sleep as evidence.
            while (self.lab.work / "ready.txt").lstat().st_size != len(self.nonce):
                require(self.process.poll() is None and time.monotonic() < deadline,
                        "owned worker readiness incomplete")
                time.sleep(.02)
            self.lab.adopt_ready(self.nonce)
            self.ready = True
            self.owned_pid()
            print("M04 supervised worker ready; retained direct child", flush=True)
            return self
        except BaseException:
            if self.process is not None:
                stop_owned(self.process)
                self._close_windows_handle()
            raise

    def owned_pid(self):
        require(self.ready and isinstance(self.process, subprocess.Popen),
                "missing owned worker")
        self.lab.check()
        require(self.lab.files.get("ready.txt", (None, None))[1] == self.nonce.encode("ascii")
                and self.process.pid == self._pid, "owned worker identity mismatch")
        require(self.process.poll() is None and self.process.pid > 0
                and self.process.pid != os.getpid(), "owned worker not live")
        return self.process.pid

    def finish(self):
        self.owned_pid()
        self.lab.add("stop.txt", b"stop")
        try:
            code = self.process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            raise RuntimeError("cooperative exit not confirmed") from None
        require(code == 0, "cooperative exit status")
        self.lab.check()

    def terminate_windows_owned(self):
        """Terminate only this newly created finite Windows maintenance worker."""
        require(self._retain_windows_identity and self._windows_handle is not None
                and self._windows_identity is not None
                and self.process is not None
                and self.process._handle is self._windows_handle,
                "missing retained Windows child handle")
        pid = self.owned_pid()
        require(pid == self._windows_identity[1], "Windows worker PID mismatch")
        handle = self._windows_handle
        # Recheck creation identity and native unsignaled state immediately
        # before the effect. The effect uses this same handle, not its PID.
        _verify_windows_handle(self._windows_identity, _windows_handle_snapshot(handle),
                               WAIT_LIVE, STILL_ACTIVE)
        _request_windows_stop(handle)
        try:
            code = self.process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            raise GuardError("owned Windows termination timeout") from None
        require(code == WINDOWS_STOP_EXIT, "owned Windows termination exit mismatch")
        _verify_windows_handle(self._windows_identity, _windows_handle_snapshot(handle),
                               WAIT_SIGNALED, WINDOWS_STOP_EXIT)
        self.lab.check()
        print("M04 supervised Windows retained handle termination verified; exit=73; signaled=true",
              flush=True)

    def _close_windows_handle(self):
        if self._windows_handle is not None:
            require(self.process.returncode is not None
                    and self.process._handle is self._windows_handle,
                    "Windows handle cleanup not confirmed")
            # Popen's CPython Handle.Close is idempotent and owns this handle.
            # Do not close a live or unconfirmed process handle.
            self._windows_handle.Close()
            require(self._windows_handle.closed, "Windows handle close not confirmed")
            print("M04 supervised Windows retained handle closed", flush=True)

    def __exit__(self, typ, value, traceback):
        if self.process is not None:
            # Cleanup uses retained Popen, never a saved PID or lookup.
            stop_owned(self.process)
            self._close_windows_handle()
            print(f"M04 supervised worker reaped; status={self.process.returncode}", flush=True)
        self.lab.check()


def powershell_argv(label, executable, key):
    """Fixed command table only; no fallback transport or learner input."""
    require(label in PS, "not a PowerShell runtime")
    table = command_table(label)
    require(key in table, "not a fixed M04 operation")
    setup = "$ErrorActionPreference = 'Stop'; $env:PSModulePath = $env:M04_MODULES; "
    command = setup + table[key]
    if label == "Windows PowerShell":
        # M03 passed native strict stream checks with this same CLI transport.
        # M04 must independently prove its cases; no stream is discarded.
        return [str(executable), "-NoProfile", "-NonInteractive", "-Command", command]
    import base64
    encoded = base64.b64encode(command.encode("utf-16-le")).decode("ascii")
    return [str(executable), "-NoProfile", "-NonInteractive", "-EncodedCommand", encoded]


def invoke(lab, label, executable, key, worker=None, note_fd=None):
    require(label != "Windows PowerShell" or key not in ("background", "stop-job"),
            "legacy illustrative operation not executable")
    table = command_table(label)
    require(key in table, "not a fixed M04 operation")
    require((key in ("inspect", "terminate")) == (worker is not None),
            "invalid worker binding")
    require((note_fd is None and key != "denial") or
            (note_fd is not None and key == "denial" and label in POSIX),
            "descriptor guard outside native denial")
    env = environment(lab, label, executable, note_fd=note_fd)
    command = table[key]
    if label == "CMD":
        lab.serial += 1
        path = lab.add("case-" + str(lab.serial) + ".cmd",
                       ("@echo off\r\nsetlocal EnableExtensions DisableDelayedExpansion\r\n"
                        + command.replace("\n", "\r\n") + "\r\n").encode("ascii"))
        argv = [str(executable), "/d", "/e:on", "/v:off", "/s", "/c", path.name]
    elif label in PS:
        argv = powershell_argv(label, executable, key)
    else:
        prefix = ["--noprofile", "--norc"] if label == "Bash" else ["-f"]
        argv = [str(executable), *prefix, "-c", command]
    lab.check(note_fd=note_fd)
    if worker is not None:
        require(type(worker) is Worker and worker.lab is lab, "unowned worker")
        # On POSIX, do not poll/reap this child again between the live check
        # and shell TERM. A child that exits remains unreaped by this owner;
        # its PID cannot be recycled until reaped. No other reaper is used.
        env["M04_PID"] = str(worker.owned_pid())
    result = None
    try:
        result = bounded(argv, lab.work, env)
        print(f"M04 native operation label={label}; op={key}; status={result.returncode}",
              flush=True)
        if label == "Windows PowerShell":
            print(f"M04 diagnostic transport=Command op={key} "
                  f"stdout[{stream_shape(result.stdout)}] "
                  f"stderr[{stream_shape(result.stderr)}]", flush=True)
            if key in ("background", "stop-job"):
                reports, invalid, overflow = job_failure_diagnostics(result.stderr)
                print(f"M04 diagnostic job-report op={key} count={len(reports)} "
                      f"invalid={invalid} overflow={overflow}", flush=True)
                for stage, category, kind, error_id in reports:
                    print(f"M04 diagnostic job-stage op={key} stage={stage} "
                          f"category={category} kind={kind} id={error_id}", flush=True)
                contexts, invalid, overflow = job_context_diagnostics(result.stderr)
                print(f"M04 diagnostic job-context-report op={key} count={len(contexts)} "
                      f"invalid={invalid} overflow={overflow}", flush=True)
                for origin, command_name, parent, child in contexts:
                    print(f"M04 diagnostic job-context op={key} origin={origin} "
                          f"command={command_name} parent={parent} child={child}", flush=True)
        return result
    finally:
        primary = sys.exc_info()[0] is not None
        try:
            lab.check(note_fd=note_fd)
        except Exception:
            status = ("unavailable" if result is None else
                      "zero" if result.returncode == 0 else "nonzero")
            print(f"M04 diagnostic cleanup phase=operation "
                  f"primary_exception={int(primary)} operation_status={status}", flush=True)
            raise


def csv_rows(result):
    return list(csv.reader(io.StringIO(clean_output(result).decode("ascii", errors="replace"))))


def verify_inspection(label, result, pid, parent):
    if label in POSIX:
        row = lines(result, label)
        require(len(row) == 1 and row[0].split() == [str(pid).encode(), str(parent).encode()],
                "owned process/parent mismatch")
    elif label == "CMD":
        rows = csv_rows(result)
        require(len(rows) == 1 and len(rows[0]) == 5 and rows[0][1] == str(pid),
                "owned CMD process mismatch")
    else:
        records(label, result, (str(pid),))


def verify_metadata(label, result, path):
    if label in POSIX:
        st = path.lstat()
        row = lines(result, label)
        expected = [format(stat.S_IMODE(st.st_mode), "o"), str(st.st_nlink),
                    str(st.st_dev), str(st.st_ino)]
        require(len(row) == 1 and row[0].split() == [s.encode() for s in expected],
                "native metadata mismatch")
    elif label == "CMD":
        row = lines(result)
        require(len(row) == 1 and row[0].lower().endswith(b"note.txt"),
                "native attribute record mismatch")
        # ATTRIB prints attribute letters before the absolute path. Check
        # readonly in the fixed-width prefix, never log the actual path.
        require((b"R" in row[0][:10]) == readonly(path), "native readonly mismatch")
    else:
        records(label, result, ("True" if readonly(path) else "False",))


def acl_snapshot(label, invoke_case):
    result = invoke_case("acl")
    data = clean_output(result)
    if label == "CMD":
        require(b"note.txt" in data.lower(), "ACL fixture missing")
    else:
        require(len(lines(result)) == 1 and b"D:" in data, "ACL descriptor missing")
    return data


def windows_token():
    """Private independent native SID/integrity/role oracle, never print values."""
    import ctypes as c
    from ctypes import wintypes as w
    adv = c.WinDLL("advapi32", use_last_error=True)
    kernel = c.WinDLL("kernel32", use_last_error=True)
    kernel.GetCurrentProcess.restype = w.HANDLE
    kernel.CloseHandle.argtypes = [w.HANDLE]
    kernel.LocalFree.argtypes = [c.c_void_p]
    kernel.LocalFree.restype = c.c_void_p
    adv.OpenProcessToken.argtypes = [w.HANDLE, w.DWORD, c.POINTER(w.HANDLE)]
    adv.GetTokenInformation.argtypes = [w.HANDLE, c.c_int, c.c_void_p, w.DWORD,
                                        c.POINTER(w.DWORD)]
    adv.ConvertSidToStringSidW.argtypes = [c.c_void_p, c.POINTER(c.c_void_p)]
    handle = w.HANDLE()
    require(adv.OpenProcessToken(kernel.GetCurrentProcess(), 8, c.byref(handle)), "token unavailable")
    try:
        def data(kind):
            size = w.DWORD()
            adv.GetTokenInformation(handle, kind, None, 0, c.byref(size))
            require(0 < size.value <= MAX_OUTPUT, "invalid token shape")
            buf = c.create_string_buffer(size.value)
            require(adv.GetTokenInformation(handle, kind, buf, size.value, c.byref(size)),
                    "token query failed")
            return buf
        def sid(kind):
            buf = data(kind)
            pointer = c.cast(buf, c.POINTER(c.c_void_p))[0]
            string = c.c_void_p()
            require(adv.ConvertSidToStringSidW(pointer, c.byref(string)), "SID conversion failed")
            try:
                value = c.wstring_at(string.value)
                require(re.fullmatch(r"S-\d+(?:-\d+)+", value) is not None, "SID shape")
                return value
            finally:
                kernel.LocalFree(string)
        role = bool(c.WinDLL("shell32").IsUserAnAdmin())
        elevated = bool(c.cast(data(20), c.POINTER(w.DWORD))[0])
        return sid(1), sid(25), role, elevated
    finally:
        kernel.CloseHandle(handle)


def verify_identity(label, result, index):
    if label in POSIX:
        value = os.geteuid() if index == 1 else os.getegid()
        records(label, result, (str(value),))
        return os.geteuid() == 0
    sid, integrity, role, elevated = windows_token()
    if label == "CMD":
        rows = csv_rows(result)
        if index == 1:
            require(len(rows) == 1 and len(rows[0]) == 2 and rows[0][1] == sid,
                    "native user identity mismatch")
        else:
            require(sum(integrity in row for row in rows) == 1, "native integrity identity mismatch")
    else:
        records(label, result, (sid if index == 1 else ("True" if role else "False"),))
    return elevated


# M04-02: native host architecture is distinct from Python bitness,
# the CMD shell, the environment and the Windows version string.
def verify_windows_architecture_codes(processor_arch, native_machine):
    system_info = {0: "x86", 5: "arm", 9: "amd64", 12: "arm64"}
    image_machine = {0x014c: "x86", 0x01c4: "arm", 0x8664: "amd64", 0xaa64: "arm64"}
    require(type(processor_arch) is int and type(native_machine) is int
            and processor_arch in system_info and native_machine in image_machine,
            "unsupported native Windows architecture")
    require(system_info[processor_arch] == image_machine[native_machine],
            "native Windows architecture disagreement")
    return image_machine[native_machine]


def windows_native_architecture():
    """Read-only own-process/native OS queries; fail closed on disagreement.

    GetNativeSystemInfo can report an emulated architecture in some ARM
    configurations. Do not infer native host architecture from that result
    alone: require IsWow64Process2's native machine result to agree.
    """
    require(os.name == "nt", "Windows architecture API outside Windows")
    import ctypes as c
    from ctypes import wintypes as w

    class SystemInfo(c.Structure):
        _fields_ = [
            ("processor_architecture", w.WORD), ("reserved", w.WORD),
            ("page_size", w.DWORD), ("minimum_address", c.c_void_p),
            ("maximum_address", c.c_void_p), ("active_processor_mask", c.c_size_t),
            ("number_of_processors", w.DWORD), ("processor_type", w.DWORD),
            ("allocation_granularity", w.DWORD), ("processor_level", w.WORD),
            ("processor_revision", w.WORD),
        ]

    kernel = c.WinDLL("kernel32", use_last_error=True)
    kernel.GetCurrentProcess.argtypes = []
    kernel.GetCurrentProcess.restype = w.HANDLE
    kernel.GetNativeSystemInfo.argtypes = [c.POINTER(SystemInfo)]
    kernel.GetNativeSystemInfo.restype = None
    probe = getattr(kernel, "IsWow64Process2", None)
    require(probe is not None, "native Windows architecture API unavailable")
    probe.argtypes = [w.HANDLE, c.POINTER(w.USHORT), c.POINTER(w.USHORT)]
    probe.restype = w.BOOL
    info = SystemInfo()
    kernel.GetNativeSystemInfo(c.byref(info))
    require(info.page_size > 0 and info.number_of_processors > 0,
            "native Windows system info invalid")
    process_machine, native_machine = w.USHORT(), w.USHORT()
    require(probe(kernel.GetCurrentProcess(), c.byref(process_machine),
                  c.byref(native_machine)), "native Windows machine query failed")
    # Pseudo-handle of the current process: never close it.
    return verify_windows_architecture_codes(info.processor_architecture, native_machine.value)


def verify_os(label, result):
    if label in POSIX:
        host = os.uname()
        records(label, result, (host.sysname + " " + host.machine,))
    else:
        version = sys.getwindowsversion()
        expected = (version.major, version.minor, version.build)
        raw = clean_output(result)
        if label == "CMD":
            matches = re.findall(rb"\d+\.\d+\.\d+(?:\.\d+)?", raw)
            require(len(matches) == 1 and tuple(map(int, matches[0].split(b".")[:3])) == expected,
                    "native Windows version mismatch")
        else:
            row = lines(result)
            require(len(row) == 2 and re.fullmatch(rb"\d+\.\d+\.\d+(?:\.\d+)?", row[0])
                    and tuple(map(int, row[0].split(b".")[:3])) == expected
                    and row[1] in (b"True", b"False"), "native Windows version/architecture shape")
            if sys.maxsize > 2**32:
                require(row[1] == b"True", "native 64-bit OS mismatch")
        # CMD ver is OS version evidence only; not a native architecture probe.


def verify_disk(label, result, lab):
    raw = clean_output(result)
    row = lines(result, label)
    require(row and row[0].strip() == b"3", "native fixture size mismatch")
    host = shutil.disk_usage(lab.work)
    require(host.total > 0 and 0 <= host.free <= host.total, "host capacity relation")
    if label in POSIX:
        match = re.search(rb"\s+(\d+)\s+(\d+)\s+(\d+)\s+\d+%", row[-1])
        require(match is not None, "native disk fields missing")
        total, used, available = map(int, match.groups())
        require(total > 0 and 0 <= used <= total and 0 <= available <= total,
                "native capacity relation")
    elif label == "CMD":
        last = [x for x in row if x.strip()][-1]
        nums = re.findall(rb"\d+", last)
        require(len(nums) == 2 and 0 <= int(nums[-1]) <= host.total,
                "native CMD free bytes shape")
    else:
        require(len(row) == 3 and all(x.isdigit() for x in row[1:]), "native drive fields")
        free, used = map(int, row[1:])
        require(free >= 0 and used >= 0 and free + used > 0, "native drive relation")


def verify_network_fixture(result, label=None):
    require(lines(result, label) == NETWORK.rstrip(b"\n").split(b"\n"), "fictional network records")
    for row in lines(result, label):
        kind, addr, state = row.decode("ascii").split("|")
        require(ipaddress.ip_address(addr).is_loopback == (kind == "loopback")
                and state == "LISTEN", "fictional loopback classification")


def verify_listener(label, result, port):
    require(type(port) is int and 0 < port <= 65535, "invalid owned port")
    endpoint = ("127.0.0.1." if label in POSIX and sys.platform == "darwin"
                else "127.0.0.1:") + str(port)
    expected = endpoint.encode()
    matches = []
    for row in lines(result, label):
        fields = row.split()
        if label in POSIX and sys.platform.startswith("linux"):
            good = len(fields) >= 5 and fields[0] == b"LISTEN" and fields[3] == expected
        elif label in POSIX:
            good = len(fields) >= 6 and fields[0] in (b"tcp4", b"tcp") and fields[3] == expected \
                   and fields[-1] == b"LISTEN"
        else:
            good = len(fields) == 4 and fields[0] == b"TCP" and fields[1] == expected \
                   and fields[3] == b"LISTENING"
        if good:
            matches.append(True)
    require(len(matches) == 1, "native owned listener not uniquely observed")


@contextmanager
def owned_listener():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
        listener.settimeout(3)
        listener.bind(("127.0.0.1", 0))
        listener.listen(1)
        address = listener.getsockname()
        require(address[0] == "127.0.0.1" and 0 < address[1] <= 65535, "unsafe listener")
        yield listener, address


def exchange(listener, address):
    require(listener.getsockname() == address and address[0] == "127.0.0.1",
            "listener identity changed")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.settimeout(3)
        client.connect(address)
        with listener.accept()[0] as peer:
            peer.settimeout(3)
            require(peer.getpeername() == client.getsockname()
                    and client.getpeername() == address, "loopback peer mismatch")
            client.sendall(PAYLOAD)
            client.shutdown(socket.SHUT_WR)
            received = bytearray()
            while len(received) <= len(PAYLOAD):
                part = peer.recv(len(PAYLOAD) + 1)
                if not part:
                    break
                received.extend(part)
            require(bytes(received) == PAYLOAD, "loopback payload mismatch")


def permission_case(lab, label, call, change):
    path = lab.work / "note.txt"
    if label in POSIX:
        initial = mode(path)
        require(initial == 0o600, "initial mode mismatch")
    else:
        initial = readonly(path)
        require(not initial, "unexpected initial readonly")
    lab.expected_mode["note.txt"] = initial
    lab.check()
    verify_metadata(label, call("metadata"), path)
    acl = None if label in POSIX else acl_snapshot(label, call)
    if change:
        try:
            records(label, call("restrict"), ("restricted",))
            require((mode(path) == 0o400 if label in POSIX else readonly(path)),
                    "permission change not observed")
            verify_metadata(label, call("metadata"), path)
            if acl is not None:
                require(acl_snapshot(label, call) == acl, "ACL changed")
        finally:
            lab.check()
            records(label, call("restore"), ("restored",))
            require((mode(path) if label in POSIX else readonly(path)) == initial,
                    "permission restoration mismatch")
            if acl is not None:
                require(acl_snapshot(label, call) == acl, "ACL restoration mismatch")
            lab.check()


def denial_case(lab, label, call, executable=None):
    if label in POSIX and os.geteuid() != 0:
        require(executable is not None, "missing denial executable")
        path = lab.work / "note.txt"
        lab.check()
        initial = mode(path)
        require(initial == 0o600, "denial initial mode mismatch")
        with path.open("rb") as file:
            fd = file.fileno()
            info = os.fstat(fd)
            expected = lab.files["note.txt"][0]
            require((info.st_dev, info.st_ino) == expected and info.st_nlink == 1,
                    "denial descriptor mismatch")
            try:
                os.fchmod(fd, 0o200)
                lab.check(note_fd=fd)
                try:
                    with path.open("rb"):
                        pass
                except PermissionError:
                    pass
                else:
                    raise Hold("HOLD M04-03: owned POSIX fixture read was not denied")
                result = invoke(lab, label, executable, "denial", note_fd=fd)
                require(result.returncode == 1 and result.stdout == b""
                        and 0 < len(result.stderr) <= MAX_OUTPUT, "native denial status or streams")
            finally:
                info = os.fstat(fd)
                require(identity(path) == expected and info.st_nlink == 1
                        and (info.st_dev, info.st_ino) == expected,
                        "denial target changed; no blind restore")
                os.fchmod(fd, initial)
        lab.check()
        require(mode(path) == initial, "denial mode not restored")
        require(clean_output(call("access-fiction")) == ACCESS + NOTE,
                "restored native read mismatch")
        return "native-access-denial+restored-read"
    # Explicit conditional variant; never claim that fictional denial is native.
    raw = clean_output(call("access-fiction"))
    if label in POSIX or label == "CMD":
        require(raw == ACCESS + NOTE, "fictional access/positive contrast mismatch")
    else:
        require(raw in (ACCESS + NOTE + b"\n",
                        ACCESS.replace(b"\n", b"\r\n") + NOTE + b"\r\n"),
                "fictional access/positive contrast mismatch")
    return "fictional-access+native-read"


def cmd_background(lab, executable):
    """Directly owned CMD child with private readiness/input pipes.

    No nested process or file mutation; EOF releases the child if its
    supervisor exits. While the supervisor runs, deadlines bound waiting.
    """
    import threading
    env = environment(lab, "CMD", executable)
    path = lab.add("background.cmd",
                   b'@echo off\r\nsetlocal EnableExtensions DisableDelayedExpansion\r\n'
                   b'echo ready\r\n'
                   b'set "M04_SIGNAL="\r\nset /p "M04_SIGNAL="\r\n'
                   b'if errorlevel 1 exit /b 17\r\n'
                   b'if not "%M04_SIGNAL%"=="stop" exit /b 18\r\necho done\r\n')
    lab.check()
    process = subprocess.Popen([str(executable), "/d", "/e:on", "/v:off",
                                "/s", "/c", path.name], cwd=lab.work, env=env,
                               stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE)
    ready = []
    def read_ready():
        try:
            ready.append(process.stdout.readline(32))
        except OSError:
            ready.append(b"")
    reader = threading.Thread(target=read_ready, daemon=True)
    reader.start()
    try:
        reader.join(READY_TIMEOUT)
        require(not reader.is_alive() and ready == [b"ready\r\n"]
                and process.poll() is None, "CMD background readiness mismatch")
        lab.check()
        print("M04 native CMD background ready; owned child live", flush=True)
        try:
            out, err = process.communicate(b"stop\r\n", timeout=5)
        except subprocess.TimeoutExpired:
            raise RuntimeError("CMD background completion timeout") from None
        records("CMD", subprocess.CompletedProcess([], process.returncode, out, err), ("done",))
        print("M04 native CMD background exit status=0", flush=True)
    finally:
        if process.stdin is not None and not process.stdin.closed:
            process.stdin.close()
        stop_owned(process)
        reader.join(5)
        require(not reader.is_alive(), "CMD readiness reader cleanup")
        for stream in (process.stdout, process.stderr):
            if stream is not None:
                stream.close()
        lab.check()


@dataclass(frozen=True)
class Case:
    name: str
    index: int


def planned_cases():
    return tuple(Case(name, i) for name in NAMES for i in (1, 2))


def illustrative_case(label, case):
    """Only the two approved legacy slots; never native credit."""
    return label == "Windows PowerShell" and case in (Case("jobs", 2), Case("stop-process", 2))


def run_case(lab, label, executable, case):
    require(case in planned_cases(), "not a fixed M04 case")
    require(not illustrative_case(label, case), "legacy illustrative case not executable")
    name, index = case.name, case.index
    call = lambda key: invoke(lab, label, executable, key)
    env = environment(lab, label, executable)
    evidence = "native"
    if name == "processes":
        with Worker(lab, env) as worker:
            pid = worker.owned_pid()
            verify_inspection(label, invoke(lab, label, executable, "inspect", worker),
                              pid, os.getpid())
            require(worker.owned_pid() == pid, "worker identity changed")
            worker.finish()
    elif name == "jobs":
        if index == 1:
            records(label, call("foreground"), ("done",))
        elif label == "CMD":
            cmd_background(lab, executable)
            evidence = "native-CMD-supervised-background"
        else:
            records(label, call("background"), ("done",))
    elif name == "stop-process":
        if index == 1:
            with Worker(lab, env) as worker:
                records(label, call("cooperative"), ("cooperative",))
                worker.finish()
            evidence = "native-shell+supervised-cooperative"
        elif label == "CMD":
            with Worker(lab, env, retain_windows_identity=True) as worker:
                pid = worker.owned_pid()
                verify_inspection(label, invoke(lab, label, executable, "inspect", worker),
                                  pid, os.getpid())
                worker.terminate_windows_owned()
            require(worker._windows_handle.closed, "Windows child handle not closed")
            evidence = "native-CMD-inspection+supervised-Windows-handle-stop"
        elif label in PS:
            records(label, call("stop-job"), ("stopped",))
        else:
            with Worker(lab, env) as worker:
                records(label, invoke(lab, label, executable, "terminate", worker),
                        ("requested",))
                try:
                    code = worker.process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    raise RuntimeError("TERM exit not confirmed") from None
                require(code == -signal.SIGTERM, "TERM result mismatch")
    elif name == "permissions":
        permission_case(lab, label, call, index == 2)
    elif name == "identity":
        elevated = verify_identity(label, call("uid" if index == 1 else "gid"), index)
        evidence = "native-identity-elevated-context" if elevated else "native-identity"
    elif name == "system-info":
        if index == 1:
            verify_os(label, call("os"))
            if label == "CMD":
                architecture = windows_native_architecture()
                print(f"M04 supervised Windows native architecture verified; architecture={architecture}",
                      flush=True)
                evidence = "native-CMD-version+supervised-Windows-architecture"
        else:
            verify_disk(label, call("disk"), lab)
    elif name == "network-diagnostics":
        if index == 1:
            verify_network_fixture(call("network-fixture"), label)
            evidence = "fictional-network+native-read"
        else:
            with owned_listener() as (listener, address):
                verify_listener(label, call("listener"), address[1])
                exchange(listener, address)
            require(listener.fileno() == -1, "listener cleanup not confirmed")
            print("M04 supervised loopback exchange verified; owned sockets closed", flush=True)
            evidence = "native-Windows-netstat+supervised-loopback" if label in PS else "native-listener+supervised-loopback"
    elif name == "error-diagnostics":
        if index == 1:
            records(label, call("missing"), ("absent",))
        else:
            evidence = denial_case(lab, label, call, executable)
    elif name == "troubleshooting":
        if index == 1:
            records(label, call("missing-note"), ("missing",))
            lab.add("ready-note.txt", b"ready\n")
            records(label, call("read-note"), ("ready",))
        else:
            records(label, call("contrast"), ("resolved",))
    lab.check()
    return evidence


def ps51_documents_probes(executable):
    """Retired comparison helper retained for synthetic safety regressions only."""
    safe = True
    for variant in ("baseline", "documents"):
        print(f"M04 diagnostic comparison variant={variant}: START", flush=True)
        verified = False
        try:
            with laboratory() as lab:
                if variant == "documents":
                    lab.prepare_home_documents()
                path = lab.root / "home" / "Documents"
                if variant == "baseline":
                    try:
                        path.lstat()
                    except FileNotFoundError:
                        kind = "absent"
                    else:
                        raise GuardError("unexpected documents precondition")
                else:
                    kind = inventory_entry_kind(path)
                    require(kind == "directory", "unexpected documents precondition")
                print(f"M04 diagnostic comparison variant={variant} "
                      f"home-documents={kind}", flush=True)
                # A failed invocation, native stream/status, or cleanup is never
                # a safe negative: a clean filesystem cannot prove host exit.
                result = invoke(lab, "Windows PowerShell", executable, "background")
                records("Windows PowerShell", result, ("done",))
                verified = True
        except Exception:
            # Unknown entries remain untouched and block the gate.
            safe = False
            verified = False
            print(f"M04 diagnostic comparison variant={variant} guard=FAILED", flush=True)
        else:
            print(f"M04 diagnostic comparison variant={variant} guard=PASS", flush=True)
        outcome = "VERIFIED" if verified else "NOT-VERIFIED"
        print(f"M04 diagnostic comparison variant={variant}: {outcome}", flush=True)
    return safe


def run():
    failures = 0
    approved = 0
    groups = 0
    partial_groups = 0
    illustrative = 0
    matrix = tuple(label for label, _, _ in cases(sys.platform))
    planned = len(matrix) * len(planned_cases())
    required = sum(not illustrative_case(label, case)
                   for label in matrix for case in planned_cases())
    for label in matrix:
        try:
            executable = shell_runtime(label)
        except Exception:
            executable = None
        for name in NAMES:
            passed = 0
            required_group = 0
            for index in (1, 2):
                case = Case(name, index)
                if illustrative_case(label, case):
                    illustrative += 1
                    print(f"M04 {label} {name} case={index}: ILLUSTRATIVE "
                          "legacy-unverified; not executed; no native credit", flush=True)
                    continue
                required_group += 1
                if executable is None:
                    print(f"M04 {label} {name} case={index}: HOLD required trusted executable unavailable",
                          flush=True)
                    failures += 1
                    continue
                started = time.monotonic()
                print(f"M04 {label} {name} case={index}: START", flush=True)
                try:
                    with laboratory() as lab:
                        evidence = run_case(lab, label, executable, Case(name, index))
                except Hold as error:
                    reason = str(error)
                    if reason not in (HOLD_CMD, "HOLD M04-02: native CMD OS version verified; architecture not verified",
                                      "HOLD M04-03: owned POSIX fixture read was not denied"):
                        reason = "HOLD unspecified required native evidence"
                    print(f"M04 {label} {name} case={index}: {reason}", flush=True)
                    failures += 1
                except GuardError as error:
                    reason = str(error)
                    if not re.fullmatch(r"[A-Za-z0-9 /-]{1,120}", reason):
                        reason = "guarded case or cleanup"
                    print(f"M04 {label} {name} case={index}: FAILED {reason}", flush=True)
                    failures += 1
                except Exception:
                    # Never expose private paths, argv, raw stdout/stderr or identifiers.
                    print(f"M04 {label} {name} case={index}: FAILED guarded case or cleanup", flush=True)
                    failures += 1
                else:
                    elapsed = time.monotonic() - started
                    print(f"M04 {label} {name} case={index}: VERIFIED "
                          f"evidence={evidence}; case_status=0; elapsed={elapsed:.3f}s", flush=True)
                    passed += 1
                    approved += 1
            if passed == required_group == 2:
                print(f"M04 {label} {name}: PASS", flush=True)
                groups += 1
            elif passed == required_group == 1:
                print(f"M04 {label} {name}: PASS-REQUIRED (1 native; 1 illustrative)", flush=True)
                partial_groups += 1
            else:
                print(f"M04 {label} {name}: HOLD", flush=True)
    print(f"M04 summary: planned={planned}; required_native={required}; "
          f"principal_cases={approved}; illustrative={illustrative}; failed_or_hold={failures}; "
          f"full_groups={groups}; partial_groups={partial_groups}; "
          f"planned_groups={len(matrix) * len(NAMES)}", flush=True)
    print("No WSL, Git Bash, interactive job control or universal compatibility claim.")
    return (failures == 0 and approved == required
            and illustrative == planned - required
            and groups + partial_groups == len(matrix) * len(NAMES))


if __name__ == "__main__":
    raise SystemExit(0 if run() else 1)
