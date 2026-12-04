"""M05 representative native scenarios; fixed scripts, not Markdown execution."""
import re
import sys
import time

from scripts.shell_smoke import cases
from scripts.m04_smoke import (
    POSIX, PS, LABELS, GuardError, bounded, environment, exclusive, identity,
    laboratory, require, shell_runtime,
)

SCENARIOS = ("S1", "S2", "S3", "S4", "S5")
TARGET = "result.txt"

# Each script has a finite input domain. No user data becomes command text.
POSIX_SCRIPTS = {
    "S1": """if [ "$#" -ne 1 ] || [ "$1" != demo ]; then
  printf '%s\\n' 'invalid input' >&2; exit 2
fi
printf '%s\\n' accepted
exit 0
""",
    "S2": """report() {
  if [ "$1" = ready ]; then printf '%s\\n' process
  else printf '%s\\n' skip; fi
}
for state in ready pending ready; do
  report "$state" || exit 2
done
exit 0
""",
    "S3": """simulate() { return 7; }
if [ "$1" = ok ]; then
  printf '%s\\n' 'event=completed category=demo' >&2
  printf '%s\\n' ready; exit 0
fi
simulate
rc=$?
printf '%s\\n' 'event=failed category=demo' >&2
exit "$rc"
""",
    "S4": """if [ -e result.txt ] || [ -L result.txt ]; then
  printf '%s\\n' unchanged; exit 0
fi
if [ "$1" = dry ]; then
  printf '%s\\n' would-create; exit 0
fi
# Supervisor checks expected absence and private workspace before launch.
# Noclobber also refuses an existing regular file.
(set -C; printf '%s\\n' ready > result.txt) || exit 3
printf '%s\\n' created
exit 0
""",
    "S5": """if [ "$#" -ne 1 ] || [ "$1" != 'demo report' ]; then
  printf '%s\\n' 'invalid input' >&2; exit 2
fi
printf '%s\\n' 'report=ready'
exit 0
""",
}

CMD_SCRIPTS = {
    "S1": """if not "%~1"=="demo" goto invalid
echo accepted
exit /b 0
:invalid
>&2 echo invalid input
exit /b 2
""",
    "S2": """for %%S in (ready pending ready) do (
  call :report %%S
  if errorlevel 1 exit /b 2
)
exit /b 0
:report
if "%~1"=="ready" (echo process) else (echo skip)
exit /b 0
""",
    "S3": """if "%~1"=="ok" goto success
set "ERRORLEVEL="
call :simulate
set "rc=%ERRORLEVEL%"
>&2 echo event=failed category=demo
exit /b %rc%
:simulate
exit /b 7
:success
>&2 echo event=completed category=demo
echo ready
exit /b 0
""",
    "S4": """if exist result.txt goto unchanged
if "%~1"=="dry" goto preview
rem Supervisor verifies absence, fixed inventory and private workspace.
>result.txt echo ready
if errorlevel 1 exit /b 3
echo created
exit /b 0
:preview
echo would-create
exit /b 0
:unchanged
echo unchanged
exit /b 0
""",
    "S5": """if not "%~1"=="demo report" goto invalid
echo report=ready
exit /b 0
:invalid
>&2 echo invalid input
exit /b 2
""",
}

PS_SCRIPTS = {
    "S1": """if ($args.Count -ne 1 -or $args[0] -cne 'demo') {
    [Console]::Error.WriteLine('invalid input'); exit 2
}
Write-Output 'accepted'
exit 0
""",
    "S2": """function Write-Report($State) {
    if ($State -ceq 'ready') { Write-Output 'process' }
    else { Write-Output 'skip' }
}
foreach ($state in @('ready', 'pending', 'ready')) {
    Write-Report $state
}
exit 0
""",
    "S3": """if ($args[0] -ceq 'ok') {
    [Console]::Error.WriteLine('event=completed category=demo')
    Write-Output 'ready'; exit 0
}
if ($args[0] -ceq 'native') {
    & $env:ComSpec /d /v:off /c 'exit 7'
    $rc = $LASTEXITCODE
    if ($rc -ne 7) { exit 3 }
    [Console]::Error.WriteLine('event=failed category=native')
    exit $rc
}
try {
    throw 'demo failure'
} catch {
    [Console]::Error.WriteLine('event=failed category=demo')
    exit 7
}
exit 0
""",
    "S4": """$path = [IO.Path]::Combine($PWD.ProviderPath, 'result.txt')
if ([IO.File]::Exists($path)) {
    Write-Output 'unchanged'; exit 0
}
if ($args[0] -ceq 'dry') { Write-Output 'would-create'; exit 0 }
$bytes = [Text.Encoding]::ASCII.GetBytes("ready" + [char]10)
$stream = [IO.File]::Open($path, [IO.FileMode]::CreateNew)
try { $stream.Write($bytes, 0, $bytes.Length) }
finally { $stream.Dispose() }
Write-Output 'created'
exit 0
""",
    "S5": """if ($args.Count -ne 1 -or $args[0] -cne 'demo report') {
    [Console]::Error.WriteLine('invalid input'); exit 2
}
Write-Output 'report=ready'
exit 0
""",
}

INPUTS = {
    "S1": (("demo",), ()),
    "S2": ((),),
    "S3": (("fail",), ("ok",)),
    "S4": (("dry",), ("apply",)),
    "S5": (("demo report",), ()),
}


def script_spec(label, scenario):
    require(label in LABELS and scenario in SCENARIOS, "not a fixed M05 script")
    if label in POSIX:
        suffix, body = ".sh", POSIX_SCRIPTS[scenario]
    elif label == "CMD":
        suffix = ".cmd"
        body = ("@echo off\nsetlocal EnableExtensions DisableDelayedExpansion\n"
                + CMD_SCRIPTS[scenario]).replace("\n", "\r\n")
    else:
        suffix = ".ps1"
        body = ("$ErrorActionPreference = 'Stop'\n"
                "$env:PSModulePath = $env:M04_MODULES\n" + PS_SCRIPTS[scenario])
    return scenario.lower() + suffix, body.encode("ascii")


def materialize(lab, label, scenario):
    lab.check()
    name, data = script_spec(label, scenario)
    require(name not in lab.files, "duplicate script")
    path = lab.work / name
    exclusive(path, data)
    lab.files[name] = (identity(path), data)
    lab.check()
    return path


def fixed_argv(label, executable, scenario, inputs):
    name, _ = script_spec(label, scenario)
    allowed = INPUTS[scenario]
    if label in PS and scenario == "S3":
        allowed += (("native",),)
    require(type(inputs) is tuple and inputs in allowed, "not a fixed M05 input")
    if label == "CMD":
        return [str(executable), "/d", "/e:on", "/v:off", "/s", "/c", name, *inputs]
    if label in PS:
        return [str(executable), "-NoProfile", "-NonInteractive", "-File",
                ".\\" + name, *inputs]
    prefix = ["--noprofile", "--norc"] if label == "Bash" else ["-f"]
    return [str(executable), *prefix, "./" + name, *inputs]


def fixture_bytes(label):
    require(label in LABELS, "unknown shell")
    return b"ready\r\n" if label == "CMD" else b"ready\n"


def target_present(lab, label):
    # Reject all unknown work entries, including dangling links, before launch.
    lab.check()
    if TARGET not in lab.files:
        return False
    require(lab.files[TARGET][1] == fixture_bytes(label), "conflicting target")
    return True


def work_snapshot(lab):
    lab.check()
    # Atime may change during verification. Do not compare runtime cache
    # metadata: only the fixed work inventory is the curricular effect.
    result = {}
    for name, (expected, data) in lab.files.items():
        path = lab.work / name
        info = path.lstat()
        require(identity(path) == expected, "snapshot identity changed")
        result[name] = (expected, data, info.st_size, info.st_mtime_ns,
                        info.st_ctime_ns, info.st_mode,
                        getattr(info, "st_file_attributes", 0))
    return result


def verify_streams(label, result, status, stdout=(), stderr=()):
    require(label in LABELS, "unknown shell")
    def matches(data, expected):
        if not expected:
            return data == b""
        endings = (b"\n",) if label in POSIX else (b"\r\n", b"\n")
        return any(data == e.join(x.encode("ascii") for x in expected) + e
                   for e in endings)
    require(result.returncode == status and matches(result.stdout, stdout)
            and matches(result.stderr, stderr), "unexpected exact streams or status")


def adopt_target(lab, label):
    lab.check((TARGET,))
    require(TARGET not in lab.files, "target already registered")
    path = lab.work / TARGET
    data = fixture_bytes(label)
    actual = identity(path)
    require(path.lstat().st_size == len(data) and path.read_bytes() == data,
            "created target bytes mismatch")
    require(identity(path) == actual, "created target replaced")
    lab.files[TARGET] = (actual, data)
    lab.check()


def invoke(lab, label, executable, scenario, inputs):
    argv = fixed_argv(label, executable, scenario, inputs)
    name, data = script_spec(label, scenario)
    lab.check()
    require(name in lab.files and lab.files[name][1] == data, "script not registered")
    create = scenario == "S4" and not target_present(lab, label) and inputs == ("apply",)
    before = work_snapshot(lab)
    env = environment(lab, label, executable)
    lab.check()
    result = bounded(argv, lab.work, env)
    # Only a successful first apply may introduce the fixed target. Unsafe or
    # unexpected state blocks cleanup as well as native credit.
    if create and result.returncode == 0:
        adopt_target(lab, label)
    after = work_snapshot(lab)
    expected = set(before) | ({TARGET} if create and result.returncode == 0 else set())
    require(set(after) == expected and all(after[k] == v for k, v in before.items()),
            "unexpected work mutation")
    phase = ("missing" if not inputs and scenario in ("S1", "S5") else
             "fixed" if not inputs or scenario in ("S1", "S5") else inputs[0])
    print(f"M05 native label={label} scenario={scenario} phase={phase} "
          f"status={result.returncode}", flush=True)
    return result


def run_case(lab, label, executable, scenario):
    materialize(lab, label, scenario)
    def call(inputs, status, out=(), err=()):
        verify_streams(label, invoke(lab, label, executable, scenario, inputs),
                       status, out, err)
    if scenario == "S1":
        call(("demo",), 0, ("accepted",))
        call((), 2, err=("invalid input",))
    elif scenario == "S2":
        call((), 0, ("process", "skip", "process"))
    elif scenario == "S3":
        call(("fail",), 7, err=("event=failed category=demo",))
        call(("ok",), 0, ("ready",), ("event=completed category=demo",))
        if label in PS:
            call(("native",), 7, err=("event=failed category=native",))
    elif scenario == "S4":
        require(not target_present(lab, label), "target not initially absent")
        before = work_snapshot(lab)
        call(("dry",), 0, ("would-create",))
        require(work_snapshot(lab) == before and not target_present(lab, label),
                "dry run mutated work")
        call(("apply",), 0, ("created",))
        first = work_snapshot(lab)
        require(set(first) == set(before) | {TARGET}
                and target_present(lab, label), "first apply not verified")
        call(("apply",), 0, ("unchanged",))
        require(work_snapshot(lab) == first, "repeat mutated work")
        call(("dry",), 0, ("unchanged",))
        require(work_snapshot(lab) == first, "existing dry run mutated work")
        print("M05 S4 evidence=absent-dry-unchanged,created-exact,repeat-unchanged,"
              "existing-dry-unchanged", flush=True)
    elif scenario == "S5":
        call(("demo report",), 0, ("report=ready",))
        call((), 2, err=("invalid input",))
    else:
        raise GuardError("unknown M05 scenario")


def version_probe(label, executable, version_args):
    with laboratory() as lab:
        env = environment(lab, label, executable)
        result = bounded([str(executable), *version_args[1:]], lab.work, env)
        require(result.returncode == 0 and not result.stderr, "version probe failed")
        # Print only the bounded numeric version, never raw paths or output.
        match = re.search(rb"\d{1,5}(?:\.\d{1,6}){1,4}", result.stdout)
        require(match is not None, "missing version evidence")
        version = match.group().decode("ascii")
        lab.check()
    print(f"M05 runtime label={label} version={version}", flush=True)


def run():
    matrix = cases(sys.platform)
    planned = len(matrix) * len(SCENARIOS)
    passed = 0
    failures = 0
    for label, _, version_args in matrix:
        try:
            executable = shell_runtime(label)
            version_probe(label, executable, version_args)
        except Exception:
            print(f"M05 {label}: HOLD trusted runtime or version evidence", flush=True)
            failures += len(SCENARIOS)
            continue
        for scenario in SCENARIOS:
            start = time.monotonic()
            print(f"M05 {label} {scenario}: START", flush=True)
            try:
                with laboratory() as lab:
                    run_case(lab, label, executable, scenario)
            except Exception:
                # No raw paths, subprocess output or exception text in logs.
                print(f"M05 {label} {scenario}: FAILED guarded scenario or cleanup",
                      flush=True)
                failures += 1
            else:
                passed += 1
                print(f"M05 {label} {scenario}: VERIFIED elapsed={time.monotonic()-start:.3f}s",
                      flush=True)
    print(f"M05 summary: planned={planned}; required_native={planned}; "
          f"verified={passed}; failed_or_hold={failures}; scheduling=documentary-only",
          flush=True)
    return passed == planned and failures == 0


if __name__ == "__main__":
    raise SystemExit(0 if run() else 1)
