"""M06 representative observations in owned fixtures; never execute Markdown."""
import csv
import io
import json
import os
from pathlib import Path
import re
import sys

from scripts.shell_smoke import cases
from scripts.m04_smoke import (
    LABELS, POSIX, PS, GuardError, Worker, bounded, environment, exclusive,
    identity, laboratory, require, shell_runtime, system_root, verified_executable,
)
from scripts.m05_smoke import verify_streams, work_snapshot

SCENARIOS = ("S1", "S2", "S3", "S4")
REPORT = "demo report.txt"
GOOD_JSON = b'{"name":"demo report","count":2}\n'
GOOD_CSV = b'name,count\n"demo, report",2\n'
BAD_JSON = b'{"name":"demo report","count":3}\n'
BAD_CSV = b'name,count\n"demo, report",3\n'
# Only fixed phases, script bodies and owned file names; no learner input.
PHASES = {
    "S1": ("found", "absent"),
    "S2": ("cwd", "read", "missing"),
    "S3": ("absent", "ready"),
    "S4": ("good", "bad"),
}
POSIX_CODE = {
    ("S1", "found"): 'command -v sh || exit 9\nexit 0\n',
    ("S1", "absent"): 'command -v m06-demo-absent-4821 >/dev/null 2>&1; rc=$?\n'
                      'test "$rc" -eq 1 || exit 9\nprintf "%s\\n" absent\nexit 1\n',
    ("S2", "cwd"): 'pwd -P || exit 9\nexit 0\n',
    ("S2", "read"): '/bin/cat "./demo report.txt" || exit 9\nexit 0\n',
    ("S2", "missing"): '/bin/cat ./missing.txt >/dev/null 2>&1; rc=$?\n'
                       'test "$rc" -ne 0 && test ! -e missing.txt || exit 9\n'
                       'printf "%s\\n" missing\nexit 2\n',
    ("S3", "absent"): 'test ! -e ready.txt && test ! -L ready.txt || exit 9\n'
                      'printf "%s\\n" not-ready\nexit 2\n',
    ("S3", "ready"): 'test -f ready.txt && /bin/cat ready.txt || exit 9\nexit 0\n',
}
CMD_CODE = {
    ("S1", "found"): '"%SystemRoot%\\System32\\where.exe" $PATH:cmd.exe\n'
                     'if errorlevel 1 exit /b 9\nexit /b 0\n',
    ("S1", "absent"): '"%SystemRoot%\\System32\\where.exe" $PATH:m06-demo-absent-4821.exe >nul 2>&1\n'
                      'if not "%errorlevel%"=="1" exit /b 9\necho absent\nexit /b 1\n',
    ("S2", "cwd"): 'cd\nexit /b 0\n',
    ("S2", "read"): 'type "demo report.txt"\nif errorlevel 1 exit /b 9\nexit /b 0\n',
    ("S2", "missing"): 'type missing.txt >nul 2>&1\nif not errorlevel 1 exit /b 9\n'
                       'if exist missing.txt exit /b 9\necho missing\nexit /b 2\n',
    ("S3", "absent"): 'if exist ready.txt exit /b 9\necho not-ready\nexit /b 2\n',
    ("S3", "ready"): 'if not exist ready.txt exit /b 9\ntype ready.txt\n'
                     'if errorlevel 1 exit /b 9\nexit /b 0\n',
}
PS_CODE = {
    ("S1", "found"): "$t = @(Get-Command cmd.exe -CommandType Application -ErrorAction Stop)\n"
                     "if ($t.Count -ne 1) { exit 9 }; $t[0].Source; exit 0\n",
    ("S1", "absent"): "try { $null = Get-Command m06-demo-absent-4821.exe -CommandType Application "
                      "-ErrorAction Stop; exit 9 }\n"
                      "catch [System.Management.Automation.CommandNotFoundException] "
                      "{ 'absent'; exit 1 }\n",
    ("S2", "cwd"): "(Get-Location).ProviderPath; exit 0\n",
    ("S2", "read"): "Get-Content -LiteralPath './demo report.txt' -ErrorAction Stop; exit 0\n",
    ("S2", "missing"): "try { $null = Get-Content -LiteralPath './missing.txt' -ErrorAction Stop; exit 9 }\n"
                       "catch [System.Management.Automation.ItemNotFoundException] { 'missing'; exit 2 }\n",
    ("S3", "absent"): "if (Test-Path -LiteralPath ready.txt) { exit 9 }; 'not-ready'; exit 2\n",
    ("S3", "ready"): "if (-not (Test-Path -LiteralPath ready.txt -PathType Leaf)) { exit 9 }\n"
                     "$value = Get-Content -LiteralPath ready.txt -Raw -ErrorAction Stop\n"
                     "[Console]::Write($value); exit 0\n",
}


def script_spec(label, scenario, phase):
    require(label in LABELS and scenario in PHASES and phase in PHASES[scenario],
            "not a fixed M06 phase")
    if scenario == "S4":
        # Fixed map, not user-controlled command construction.
        stem = {"good": "demo", "bad": "bad"}[phase]
        if label in POSIX:
            body = f"/bin/cat {stem}.json && /bin/cat {stem}.csv || exit 9\nexit 0\n"
        elif label == "CMD":
            body = (f"type {stem}.json\nif errorlevel 1 exit /b 9\n"
                    f"type {stem}.csv\nif errorlevel 1 exit /b 9\nexit /b 0\n")
        else:
            body = (
                f"$j = Get-Content -LiteralPath {stem}.json -Raw -ErrorAction Stop | ConvertFrom-Json -ErrorAction Stop\n"
                f"$c = @(Import-Csv -LiteralPath {stem}.csv -ErrorAction Stop)\n"
                "if ($c.Count -ne 1 -or $null -eq $j) { exit 9 }\n"
                "if ($j.name -isnot [string] -or ($j.count -isnot [int] -and $j.count -isnot [long]) "
                "-or $c[0].name -isnot [string] -or $c[0].count -isnot [string]) { exit 9 }\n"
                "$j.name; $j.count; $c[0].name; $c[0].count; exit 0\n"
            )
    else:
        table = POSIX_CODE if label in POSIX else CMD_CODE if label == "CMD" else PS_CODE
        body = table[(scenario, phase)]
    if label in POSIX:
        suffix = ".sh"
    elif label == "CMD":
        suffix = ".cmd"
        body = ("@echo off\nsetlocal EnableExtensions DisableDelayedExpansion\n"
                "set ERRORLEVEL=\n" + body).replace("\n", "\r\n")
    else:
        suffix = ".ps1"
        body = ("$ErrorActionPreference = 'Stop'\n"
                "$env:PSModulePath = $env:M04_MODULES\n" + body)
    return scenario.lower() + "-" + phase + suffix, body.encode("ascii")


def put(lab, name, data):
    # Lab.add accepts only its historical suffixes; extend fixed M06 names
    # here, without weakening Lab.check or changing the existing harness.
    allowed = {REPORT, "demo.json", "demo.csv", "bad.json", "bad.csv"}
    allowed.update(script_spec(label, scenario, phase)[0]
                   for label in LABELS for scenario in SCENARIOS for phase in PHASES[scenario])
    require(name in allowed and name not in lab.files and type(data) is bytes,
            "unexpected or duplicate M06 fixture")
    lab.check()
    path = lab.work / name
    exclusive(path, data)
    lab.files[name] = (identity(path), data)
    lab.check()


def fixed_argv(label, executable, scenario, phase):
    name, _ = script_spec(label, scenario, phase)
    if label == "CMD":
        return [str(executable), "/d", "/e:on", "/v:off", "/s", "/c", name]
    if label in PS:
        return [str(executable), "-NoProfile", "-NonInteractive", "-File", ".\\" + name]
    prefix = ["--noprofile", "--norc"] if label == "Bash" else ["-f"]
    return [str(executable), *prefix, "./" + name]


def invoke(lab, label, executable, scenario, phase):
    name, data = script_spec(label, scenario, phase)
    require(name in lab.files and lab.files[name][1] == data, "fixed script missing")
    before = work_snapshot(lab)
    env = environment(lab, label, executable)
    if label == "CMD" and scenario == "S1":
        verified_executable(system_root() / "System32/where.exe")
    if label in POSIX and (scenario in ("S2", "S4") or
                            (scenario == "S3" and phase == "ready")):
        verified_executable("/bin/cat")
    result = bounded(fixed_argv(label, executable, scenario, phase), lab.work, env)
    require(work_snapshot(lab) == before, "M06 work mutation")
    print(f"M06 native label={label} scenario={scenario} phase={phase} status={result.returncode}",
          flush=True)
    return result


def path_record(label, result):
    require(result.returncode == 0 and not result.stderr, "path lookup status")
    data = result.stdout
    endings = (b"\n",) if label in POSIX else (b"\r\n", b"\n")
    ending = next((e for e in endings if data.endswith(e)), None)
    require(ending is not None, "path line termination")
    data = data[:-len(ending)]
    require(bool(data) and not any(x in data for x in (b"\r", b"\n", b"\0")),
            "not a single path")
    # The runner paths are expected to be ASCII or UTF-8. No raw path logging.
    p = Path(os.fsdecode(data) if label in POSIX else data.decode("utf-8"))
    require(p.is_absolute(), "relative observed path")
    return p


def check_path(label, result, expected, directory=False):
    p = path_record(label, result)
    if directory:
        require(identity(p, True) == identity(expected, True), "cwd identity mismatch")
    else:
        require(verified_executable(p) == verified_executable(expected),
                "resolved executable mismatch")


def normalized_text(label, data):
    require(type(data) is bytes and data.endswith(b"\n"), "missing data newline")
    if label in POSIX:
        require(b"\r" not in data, "POSIX data line ending")
    elif b"\r" in data:
        rest = data.replace(b"\r\n", b"")
        require(b"\r" not in rest and b"\n" not in rest, "mixed line endings")
        data = data.replace(b"\r\n", b"\n")
    return data


def parse_records(json_bytes, csv_bytes):
    """Independent stdlib oracle; syntax and intended schema are distinct."""
    def unique(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, "duplicate JSON key")
            result[key] = value
        return result
    try:
        j = json.loads(json_bytes.decode("ascii"), object_pairs_hook=unique)
        rows = list(csv.reader(io.StringIO(csv_bytes.decode("ascii"), newline=""), strict=True))
    except (ValueError, UnicodeError, csv.Error):
        raise GuardError("invalid structured syntax") from None
    require(type(j) is dict and set(j) == {"name", "count"}
            and type(j["name"]) is str and type(j["count"]) is int,
            "JSON schema mismatch")
    require(len(rows) == 2 and rows[0] == ["name", "count"] and len(rows[1]) == 2,
            "CSV schema mismatch")
    return j["name"], j["count"], rows[1][0], rows[1][1]


EXPECTED = ("demo report", 2, "demo, report", "2")
CONTRAST = ("demo report", 3, "demo, report", "3")


def semantic_oracle(observed):
    require(observed == EXPECTED, "semantic mismatch")


def check_data(label, result, json_bytes, csv_bytes):
    records = parse_records(json_bytes, csv_bytes)
    if label in PS:
        verify_streams(label, result, 0, tuple(str(v) for v in records))
    else:
        require(result.returncode == 0 and not result.stderr, "text transport status")
        data = normalized_text(label, result.stdout)
        # Exact transport first; parse the observed bytes, not just fixtures.
        expected = json_bytes.replace(b"\r\n", b"\n") + csv_bytes.replace(b"\r\n", b"\n")
        require(data == expected, "text transport mismatch")
        j, sep, c = data.partition(b"\n")
        require(bool(sep), "missing JSON/CSV boundary")
        require(parse_records(j + sep, c) == records, "transport semantic mismatch")
    return records


def run_case(lab, label, executable, scenario):
    require(scenario in SCENARIOS, "unknown M06 scenario")
    for phase in PHASES[scenario]:
        put(lab, *script_spec(label, scenario, phase))
    def call(phase):
        return invoke(lab, label, executable, scenario, phase)
    if scenario == "S1":
        expected = Path("/bin/sh") if label in POSIX else system_root() / "System32/cmd.exe"
        check_path(label, call("found"), expected)
        verify_streams(label, call("absent"), 1, ("absent",))
        print("M06 S1 evidence=trusted-identity,absence,status", flush=True)
    elif scenario == "S2":
        put(lab, REPORT, b"ready\r\n" if label == "CMD" else b"ready\n")
        require("missing.txt" not in lab.files, "missing fixture registered")
        before = work_snapshot(lab)
        check_path(label, call("cwd"), lab.work, directory=True)
        verify_streams(label, call("read"), 0, ("ready",))
        verify_streams(label, call("missing"), 2, ("missing",))
        require(work_snapshot(lab) == before, "workspace changed")
        print("M06 S2 evidence=cwd-identity,relative-space-read,missing,unchanged", flush=True)
    elif scenario == "S3":
        verify_streams(label, call("absent"), 2, ("not-ready",))
        env = environment(lab, label, executable)
        with Worker(lab, env) as worker:
            worker.owned_pid()
            result = call("ready")
            require(result.returncode == 0 and not result.stderr
                    and result.stdout == worker.nonce.encode("ascii"),
                    "native readiness mismatch")
            worker.owned_pid()
            worker.finish()
            require(worker.process.returncode == 0, "cooperative exit not confirmed")
        require(worker.process.returncode == 0, "worker reap status")
        lab.check()
        print("M06 S3 evidence=native-absent,native-ready,harness-owned-exit=0,reaped", flush=True)
    else:
        data = {"demo.json": GOOD_JSON, "demo.csv": GOOD_CSV,
                "bad.json": BAD_JSON, "bad.csv": BAD_CSV}
        if label == "CMD":
            data = {k: v.replace(b"\n", b"\r\n") for k, v in data.items()}
        for name, content in data.items():
            put(lab, name, content)
        before = work_snapshot(lab)
        first = call("good")
        semantic_oracle(check_data(label, first, data["demo.json"], data["demo.csv"]))
        again = call("good")
        semantic_oracle(check_data(label, again, data["demo.json"], data["demo.csv"]))
        require((first.returncode, first.stdout, first.stderr) ==
                (again.returncode, again.stdout, again.stderr), "repeat output differs")
        wrong = check_data(label, call("bad"), data["bad.json"], data["bad.csv"])
        require(wrong == CONTRAST, "wrong contrast evidence")
        try:
            semantic_oracle(wrong)
        except GuardError:
            pass
        else:
            raise GuardError("incorrect record accepted")
        require(work_snapshot(lab) == before, "structured workflow mutated work")
        kind = "structured" if label in PS else "text-transport"
        print(f"M06 S4 evidence={kind},stdlib-oracle,repeat-unchanged,semantic-negative-rejected",
              flush=True)


def version_probe(label, executable, version_args):
    with laboratory() as lab:
        result = bounded([str(executable), *version_args[1:]], lab.work,
                         environment(lab, label, executable))
        require(result.returncode == 0 and not result.stderr, "version probe status")
        match = re.search(rb"\d{1,5}(?:\.\d{1,6}){1,4}", result.stdout)
        require(match is not None, "version evidence missing")
        lab.check()
        version = match.group().decode("ascii")
    print(f"M06 runtime label={label} version={version}", flush=True)


def run():
    matrix = cases(sys.platform)
    planned = len(matrix) * len(SCENARIOS)
    verified = failures = 0
    for label, _, version_args in matrix:
        try:
            executable = shell_runtime(label)
            version_probe(label, executable, version_args)
        except Exception:
            print(f"M06 {label}: HOLD trusted runtime or version evidence", flush=True)
            failures += len(SCENARIOS)
            continue
        for scenario in SCENARIOS:
            print(f"M06 {label} {scenario}: START", flush=True)
            try:
                with laboratory() as lab:
                    run_case(lab, label, executable, scenario)
            except Exception:
                print(f"M06 {label} {scenario}: FAILED guarded scenario or cleanup", flush=True)
                failures += 1
            else:
                verified += 1
                print(f"M06 {label} {scenario}: VERIFIED", flush=True)
    print(f"M06 summary: planned={planned}; required_native={planned}; verified={verified}; "
          f"failed_or_hold={failures}; editor-git-optional-tools=documentary", flush=True)
    return verified == planned and failures == 0


if __name__ == "__main__":
    raise SystemExit(0 if run() else 1)
