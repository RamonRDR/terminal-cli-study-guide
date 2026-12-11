"""M09 fixed reference exercises. Never execute catalog, Markdown or learner input."""
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys

from scripts.shell_smoke import cases
from scripts.m04_smoke import (Lab, GuardError, POSIX, PS, LABELS, bounded, environment,
    exclusive, identity, require, shell_runtime, system_root, verified_executable, plain)
from scripts.m05_smoke import work_snapshot, verify_streams
from scripts.m07_smoke import version_of
from scripts.m08_smoke import PS_UTILITY_PROVENANCE, utility_preflight, windows_file_version
from scripts.validate_assessments import check_repository

SLOTS = ("CJ01", "CM01", "CS01")
CAT = b"cat"
CAR = b"car"
GOOD = "77af778b51abd4a3c51c5ddd97204a9c3ae614ebccb75a606c3b6865aed6744e"
CHANGED = "2b2961a431b23c9007efe270c1d7eb79c19d4192d7cd2d924176eb0b19e7d2a1"
NOTE = "task note.txt"
FIXTURES = {
    "read": {NOTE: b"violet\n"},
    "missing-read": {},
    "wrong-type": {NOTE: None},
    "child": {},
    "hash": {"good.txt": CAT, "changed.txt": CAR},
}
TIMEOUT = 10
COUNTS = {"scenario_completed": 0, "guarded": 0, "shell_probes": 0, "hash_tool_probes": 0}


class FixtureTree:
    """Fixed flat owned fixture set in private Lab; no arbitrary paths adopted."""
    def __init__(self, lab, variant):
        require(variant in FIXTURES, "M09 unknown fixture")
        self.lab = lab
        self.root = lab.root / "data" / "m09"
        self.expected = FIXTURES[variant].copy()
        lab.check()
        require(not any(self.root.parent.iterdir()), "M09 nonempty data parent")
        self.root.mkdir()
        self.root_id = identity(self.root, True)
        self.ids = {}
        for name, data in self.expected.items():
            p = self.root / name
            if data is None:
                p.mkdir()
            else:
                exclusive(p, data)
            self.ids[name] = identity(p, data is None)
        self.initial = self.snapshot()

    def snapshot(self):
        for p, expected in self.lab.dirs.items():
            require(identity(p, True) == expected, "M09 ancestor replacement")
        require(identity(self.root, True) == self.root_id, "M09 root replacement")
        require({p.name for p in self.root.parent.iterdir()} == {"m09"}, "M09 data sibling")
        require({p.name for p in self.root.iterdir()} == set(self.expected),
                "M09 fixture inventory")
        result = {}
        for name, data in self.expected.items():
            p = self.root / name
            require(identity(p, data is None) == self.ids[name], "M09 fixture identity")
            info = p.lstat()
            if data is None:
                require(not any(p.iterdir()), "M09 wrong-type directory not empty")
            else:
                require(info.st_size == len(data) and p.read_bytes() == data
                        and identity(p) == self.ids[name], "M09 fixture bytes/type")
            result[name] = (data, self.ids[name], info.st_mode, info.st_mtime_ns,
                            info.st_ctime_ns, getattr(info, "st_file_attributes", 0))
        self.lab.check()
        return result

    def guard(self, name):
        require(name in (NOTE, "good.txt", "changed.txt", "missing.txt"), "M09 target allowlist")
        self.snapshot()
        if name not in self.expected:
            return "missing"
        if self.expected[name] is None:
            return "wrong-type"
        return "regular"

    def close(self):
        require(self.snapshot() == self.initial, "M09 final state mismatch")
        for name, data in self.expected.items():
            p = self.root / name
            require(identity(p, data is None) == self.ids[name], "M09 cleanup identity")
            if data is None:
                require(not any(p.iterdir()), "M09 unsafe directory cleanup")
                p.rmdir()
            else:
                p.unlink()
        require(identity(self.root, True) == self.root_id and not any(self.root.iterdir()),
                "M09 cleanup root")
        self.root.rmdir()


@contextmanager
def fixture(variant):
    lab = Lab()
    tree = FixtureTree(lab, variant)
    try:
        yield lab, tree
    finally:
        tree.close()
        # Inherited Lab validates exact work files and runtime cache types,
        # including independent sentinel, before removing the owned root.
        lab.close()
        require(not lab.outer.exists(), "M09 cleanup incomplete")


def fixed_script(label, slot, phase, platform_id):
    require(label in [x[0] for x in cases(platform_id)] and slot in SLOTS,
            "M09 unknown shell/slot")
    require(phase in {"CJ01": ("read",), "CM01": ("child",),
                      "CS01": ("good", "changed", "probe")}[slot], "M09 phase allowlist")
    if label in POSIX:
        prefix = "cd ../data/m09 || exit 9\n"
        suffix = ".sh"
        if slot == "CJ01":
            body = "/bin/cat 'task note.txt'\n"
        elif slot == "CM01":
            body = ("if [ \"$#\" -eq 1 ] && [ \"$1\" = green ]; then\n"
                    "  printf '%s\\n' 'result=green'; exit 0\nfi\n"
                    "printf '%s\\n' 'error=bad' >&2\nexit 6\n")
        else:
            tool = "/usr/bin/shasum" if platform_id == "darwin" else "/usr/bin/sha256sum"
            body = tool + (" --version" if phase == "probe" else
                          (" -a 256" if platform_id == "darwin" else "") +
                          (" good.txt" if phase == "good" else " changed.txt")) + "\n"
    elif label == "CMD":
        prefix = ('@echo off\nsetlocal EnableExtensions DisableDelayedExpansion\n'
                  'set ERRORLEVEL=\ncd /d ..\\data\\m09\nif errorlevel 1 exit /b 9\n')
        suffix = ".cmd"
        if slot == "CJ01":
            body = 'type "task note.txt"\nexit /b %ERRORLEVEL%\n'
        elif slot == "CM01":
            body = ('if "%~1"=="green" if "%~2"=="" (\n'
                    'echo result=green\nexit /b 0\n)\n'
                    '>&2 echo error=bad\nexit /b 6\n')
        else:
            body = ("ver\n" if phase == "probe" else
                    '"%SystemRoot%\\System32\\certutil.exe" -hashfile ' +
                    ("good.txt" if phase == "good" else "changed.txt") + " SHA256\n")
            body += "exit /b %ERRORLEVEL%\n"
    else:
        suffix = ".ps1"
        prefix = ("$ErrorActionPreference = 'Stop'\n$ProgressPreference = 'SilentlyContinue'\n"
                  "$env:PSModulePath = $env:M04_MODULES\n"
                  "Set-Location -LiteralPath '../data/m09'\n")
        if slot == "CM01":
            prefix = "param([string]$Mode)\n" + prefix
            body = ("if ($args.Count -eq 0 -and $Mode -ceq 'green') {\n"
                    "  [Console]::Out.WriteLine('result=green'); exit 0\n}\n"
                    "[Console]::Error.WriteLine('error=bad'); exit 6\n")
        elif slot == "CJ01":
            body = (
                "$manifest = Join-Path $env:M04_MODULES 'Microsoft.PowerShell.Management/Microsoft.PowerShell.Management.psd1'\n"
                "$manifest = [IO.Path]::GetFullPath($manifest)\n"
                "$loaded = @(Import-Module -Name $manifest -PassThru -ErrorAction Stop)\n"
                "if ($loaded.Count -ne 1 -or $loaded[0].Path -ine $manifest) { exit 31 }\n"
                "$commands = @(Get-Command -Name 'Microsoft.PowerShell.Management\\Get-Content' -All -ErrorAction Stop)\n"
                "if ($commands.Count -ne 1) { exit 32 }\n"
                "$command = $commands[0]\n"
                "if ($command -isnot [System.Management.Automation.CmdletInfo] -or "
                "$command.ModuleName -cne 'Microsoft.PowerShell.Management' -or "
                "$command.ImplementingType.FullName -cne 'Microsoft.PowerShell.Commands.GetContentCommand') { exit 33 }\n"
                "$value = @(& $command -LiteralPath 'task note.txt' -ErrorAction Stop)\n"
                "if ($value.Count -ne 1 -or $value[0] -isnot [string]) { exit 34 }\n"
                "[Console]::Out.WriteLine($value[0]); exit 0\n")
        else:
            edition = "Desktop" if label == "Windows PowerShell" else "Core"
            prefix += ("$module = Join-Path $env:M04_MODULES 'Microsoft.PowerShell.Utility/Microsoft.PowerShell.Utility.psd1'\n"
                       "$expectedEdition = '" + edition + "'\n" + PS_UTILITY_PROVENANCE)
            if phase == "probe":
                body = "$loaded.Version.ToString()\nexit 0\n"
            else:
                name = "good.txt" if phase == "good" else "changed.txt"
                body = ("$digest = (& $hashCommand -LiteralPath '" + name +
                        "' -Algorithm SHA256 -ErrorAction Stop).Hash\n"
                        "if ($digest -isnot [string]) { exit 35 }\n"
                        "[Console]::Out.WriteLine($digest); exit 0\n")
    content = prefix + body
    if label == "CMD":
        content = content.replace("\n", "\r\n")
    return "m09-" + slot.lower() + "-" + phase + suffix, content.encode("ascii")


def fixed_argv(label, executable, name, args):
    require(label in LABELS and args in ((), ("green",), ("bad",)), "M09 argv scope")
    suffix = ".cmd" if label == "CMD" else ".ps1" if label in PS else ".sh"
    allowed = {"m09-" + s.lower() + "-" + p + suffix for s, ps in (
        ("CJ01", ("read",)), ("CM01", ("child",)), ("CS01", ("good", "changed", "probe"))) for p in ps}
    require(name in allowed and bool(args) == ("cm01" in name), "M09 argv script")
    if label == "CMD":
        return [str(executable), "/d", "/e:on", "/v:off", "/s", "/c", name, *args]
    if label in PS:
        return [str(executable), "-NoProfile", "-NonInteractive", "-File", ".\\" + name, *args]
    return [str(executable), *(["--noprofile", "--norc"] if label == "Bash" else ["-f"]),
            "./" + name, *args]


def digest_line(label, name, data):
    require(label in LABELS and name in ("good.txt", "changed.txt") and type(data) is bytes,
            "M09 digest parser scope")
    if label == "CMD":
        # Native certutil emits a localized header/footer; require exactly
        # three lines with one digest-only middle line. Do not infer equality
        # from process status or localized success text.
        lines = data.splitlines()
        require(len(lines) == 3 and lines[0] and lines[2], "M09 certutil shape")
        pattern = rb"[0-9a-fA-F]{64}|(?:[0-9a-fA-F]{2} ){31}[0-9a-fA-F]{2}"
        require(re.fullmatch(pattern, lines[1]) is not None and
                not any(re.search(pattern, banner) for banner in (lines[0], lines[2])),
                "M09 ambiguous certutil digest")
        value = lines[1].replace(b" ", b"")
    elif label in POSIX:
        match = re.fullmatch(rb"([0-9a-fA-F]{64}) [ *]" + re.escape(name.encode("ascii")) + rb"\n", data)
        require(match is not None, "M09 digest output shape")
        value = match[1]
    else:
        match = re.fullmatch(rb"([0-9a-fA-F]{64})\r?\n", data)
        require(match is not None, "M09 digest output shape")
        value = match[1]
    return value.decode("ascii").lower()


def check_hash(label, name, result):
    require(result.returncode == 0 and result.stderr == b"", "M09 hash process status")
    require(hashlib.sha256(CAT).hexdigest() == GOOD and hashlib.sha256(CAR).hexdigest() == CHANGED
            and GOOD != CHANGED and len(CAT) == len(CAR), "M09 independent fixed oracle")
    observed = digest_line(label, name, result.stdout)
    expected = GOOD if name == "good.txt" else CHANGED
    require(observed == expected, "M09 digest independent mismatch")
    return observed, "MATCH" if observed == GOOD else "MISMATCH"


def tool_identity(label, executable, slot, platform_id):
    if slot == "CJ01" and label in POSIX:
        return verified_executable("/bin/cat")
    if slot == "CJ01" and label in PS:
        module = executable.parent / "Modules/Microsoft.PowerShell.Management/Microsoft.PowerShell.Management.psd1"
        plain(module.parent, directory=True)
        plain(module, single_link=False)
    if slot == "CS01":
        if label in PS:
            return utility_preflight(label, executable)
        return verified_executable(system_root() / "System32/certutil.exe" if label == "CMD" else
                                   "/usr/bin/shasum" if platform_id == "darwin" else "/usr/bin/sha256sum")
    return executable


def invoke(lab, tree, label, exe, slot, phase, args=()):
    name, content = fixed_script(label, slot, phase, sys.platform)
    target = NOTE if slot == "CJ01" else ("good.txt" if phase == "good" else "changed.txt") if slot == "CS01" and phase != "probe" else None
    if target is not None:
        require(tree.guard(target) == "regular", "M09 blocked native target")
    tool = tool_identity(label, exe, slot, sys.platform)
    before = tree.snapshot()
    parent = dict(os.environ)
    if name not in lab.files:
        # Lab.add admits only a narrower name pattern; register these fixed
        # script paths explicitly after exclusive creation and identity check.
        p = lab.work / name
        exclusive(p, content)
        lab.files[name] = (identity(p), content)
    require(lab.files[name][1] == content, "M09 script bytes")
    work = work_snapshot(lab)
    env = environment(lab, label, exe)
    require(tree.snapshot() == before, "M09 pre-invoke state")
    result = bounded(fixed_argv(label, exe, name, args), lab.work, env, timeout=TIMEOUT)
    require(tree.snapshot() == before and work_snapshot(lab) == work
            and dict(os.environ) == parent, "M09 state mutation")
    # Only fixed fixture output; certutil localized banners may contain lab
    # paths. Record semantic digest separately instead of exposing raw paths.
    def stream(data):
        return {"length": len(data), "sha256": hashlib.sha256(data).hexdigest()}
    print("M09 invocation " + json.dumps({"shell": label, "slot": slot, "phase": phase,
          "args": list(args), "script": name, "script_sha256": hashlib.sha256(content).hexdigest(),
          "tool": tool.name, "status": result.returncode, "stdout": stream(result.stdout),
          "stderr": stream(result.stderr), "exit_confirmed": True, "state_unchanged": True},
          sort_keys=True), flush=True)
    COUNTS["hash_tool_probes" if phase == "probe" else "scenario_completed"] += 1
    return result


def guarded(tree, name, reason, label=None, slot=None):
    require(tree.guard(name) == reason and tree.snapshot() == tree.initial, "M09 guard contrast")
    COUNTS["guarded"] += 1
    print(f"M09 guarded shell={label} slot={slot} target={name!r} reason={reason} invocations=0 state=unchanged", flush=True)


def cj01(label, exe):
    with fixture("read") as (lab, tree):
        for phase in ("positive", "repeat"):
            require(tree.guard(NOTE) == "regular", "M09 read target")
            result = invoke(lab, tree, label, exe, "CJ01", "read")
            verify_streams(label, result, 0, ("violet",))
            print(f"M09 oracle shell={label} slot=CJ01 phase={phase} line=violet count=1", flush=True)
    for variant, reason in (("missing-read", "missing"), ("wrong-type", "wrong-type")):
        with fixture(variant) as (_, tree):
            guarded(tree, NOTE, reason, label, "CJ01")
    print(f"M09 {label} CJ01 evidence=literal-read,repeat,missing-guard,type-guard,sentinel,cleanup", flush=True)


def cm01(label, exe):
    with fixture("child") as (lab, tree):
        for phase, arg, status, out, err in (
            ("positive", "green", 0, ("result=green",), ()),
            ("negative", "bad", 6, (), ("error=bad",)),
            ("repeat", "green", 0, ("result=green",), ())):
            result = invoke(lab, tree, label, exe, "CM01", "child", (arg,))
            verify_streams(label, result, status, out, err)
            print(f"M09 oracle shell={label} slot=CM01 phase={phase} status={status} "
                  f"stdout={out!r} stderr={err!r} exit=confirmed", flush=True)
    print(f"M09 {label} CM01 evidence=actual-child,streams,status,repeat,sentinel,cleanup", flush=True)


def cs01(label, exe):
    with fixture("hash") as (lab, tree):
        for phase, name, script in (("positive", "good.txt", "good"),
                                    ("negative", "changed.txt", "changed"),
                                    ("repeat", "good.txt", "good")):
            require(tree.guard(name) == "regular", "M09 hash target")
            result = invoke(lab, tree, label, exe, "CS01", script)
            digest, outcome = check_hash(label, name, result)
            print(f"M09 oracle shell={label} slot=CS01 phase={phase} digest={digest} "
                  f"expected={GOOD} outcome={outcome} comparison=independent", flush=True)
        guarded(tree, "missing.txt", "missing", label, "CS01")
    print(f"M09 {label} CS01 evidence=actual-digest,same-size,independent-compare,"
          "missing-guard,repeat,sentinel,cleanup", flush=True)


def probe(label, exe, version_args):
    with fixture("child") as (lab, tree):
        result = bounded([str(exe), *version_args[1:]], lab.work,
                         environment(lab, label, exe), timeout=TIMEOUT)
        version = version_of(result)
        require(tree.snapshot() == tree.initial, "M09 runtime probe state")
        COUNTS["shell_probes"] += 1
        print(f"M09 runtime shell={label} version={version} executable=trusted-resolved", flush=True)
        tool = tool_identity(label, exe, "CS01", sys.platform)
        result = invoke(lab, tree, label, exe, "CS01", "probe")
        version = version_of(result)
        if label == "CMD":
            version = windows_file_version(tool)
        print(f"M09 tool shell={label} name={tool.name} version={version}", flush=True)
        if label in POSIX:
            cat = tool_identity(label, exe, "CJ01", sys.platform)
            print(f"M09 tool shell={label} name={cat.name} resolution=verified-system-path", flush=True)
        elif label in PS:
            print(f"M09 tool shell={label} name=Get-Content resolution=checked-per-read", flush=True)
        else:
            print(f"M09 tool shell={label} name=type resolution=verified-CMD-builtin", flush=True)


def run():
    check_repository()
    for key in COUNTS:
        COUNTS[key] = 0
    matrix = cases(sys.platform)
    planned = len(matrix) * 3
    passed = 0
    for label, _, version_args in matrix:
        try:
            exe = shell_runtime(label)
            probe(label, exe, version_args)
        except Exception as exc:
            print(f"M09 {label}: HOLD runtime {type(exc).__name__}", flush=True)
            continue
        for slot, function in zip(SLOTS, (cj01, cm01, cs01)):
            print(f"M09 {label} {slot}: START", flush=True)
            try:
                function(label, exe)
            except Exception as exc:
                reason = str(exc) if isinstance(exc, GuardError) else type(exc).__name__
                print(f"M09 {label} {slot}: HOLD {reason}", flush=True)
            else:
                passed += 1
                print(f"M09 {label} {slot}: VERIFIED", flush=True)
    expected = {"scenario_completed": 8 * len(matrix), "guarded": 3 * len(matrix),
                "shell_probes": len(matrix), "hash_tool_probes": len(matrix)}
    print(f"M09 summary planned={planned} verified={passed} hold={planned-passed}; "
          + " ".join(f"{key}={value}" for key, value in COUNTS.items()), flush=True)
    return passed == planned and COUNTS == expected


if __name__ == "__main__":
    raise SystemExit(0 if run() else 1)
