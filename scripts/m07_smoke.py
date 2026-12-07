"""Fixed M07 representative projects; no learner input or Markdown execution."""
from contextlib import contextmanager
import os
from pathlib import Path
import re
import stat
import sys

from scripts.shell_smoke import cases
from scripts.m04_smoke import (
    LABELS, POSIX, PS, Lab, GuardError, bounded, environment, exclusive,
    identity, require, shell_runtime, system_root, verified_executable,
)
from scripts.m05_smoke import verify_streams, work_snapshot
from scripts.m06_smoke import normalized_text

PROJECTS = tuple(f"P{i:02}" for i in range(1, 9))
FULL = ("P01", "P03", "P06", "P08")
PHASES = {
    "P01": ("create", "repeat", "conflict"),
    "P02": ("good", "repeat", "missing", "extra", "size"),
    "P03": ("good", "repeat", "missing"),
    "P04": ("good", "repeat", "syntax", "blank", "semantic"),
    "P05": ("copy", "repeat", "corrupt", "occupied"),
    "P06": ("good", "repeat", "bad"),
    "P07": ("good", "repeat", "missing"),
    "P08": ("publish", "repeat", "syntax", "duplicate", "semantic", "fail-absent",
            "fail-prior", "conflict"),
}
REPORT = "demo report.txt"
READY = b"READY"
KEEP = b"KEEP"
LOG = b"INFO|task_started\nWARN|retry_requested\nERROR|task_failed\nINFO|task_finished\n"
ORDERS = b"A|2\nB|3\n"
TOTAL = b"total=5\n"
VERSION = re.compile(rb"\d{1,5}(?:\.\d{1,6}){1,4}")


def required_projects(platform_id, label):
    require(label in [item[0] for item in cases(platform_id)], "not runner shell")
    return FULL if label == "Windows PowerShell" or (
        platform_id == "darwin" and label == "Bash") else PROJECTS


def transport(label, data):
    return data.replace(b"\n", b"\r\n") if label == "CMD" else data


def workspace_tree():
    return {"input": None, "output": None, "logs": None, "input/" + REPORT: READY}


def inventory_tree():
    return {"data": None, "data/a.txt": b"A", "data/" + REPORT: b"XYZ"}


def source_tree(folder="source"):
    return {folder: None, folder + "/a.txt": b"ABC", folder + "/" + REPORT: READY}


def fixtures(project, phase, label):
    require(project in PHASES and phase in PHASES[project], "unknown M07 fixture")
    if project == "P01":
        return {"output": KEEP} if phase == "conflict" else {}
    if project == "P02":
        tree = inventory_tree()
        if phase == "missing":
            del tree["data/a.txt"]
        elif phase == "extra":
            tree["data/extra.txt"] = b"Q"
        elif phase == "size":
            tree["data/a.txt"] = b"AA"
        return tree
    if project == "P04":
        data = {"syntax": LOG + b"BROKEN|retry\n", "blank": LOG + b"\n",
                "semantic": LOG.replace(b"INFO|task_finished", b"WARN|task_finished")}.get(phase, LOG)
        return {"events.log": transport(label, data)}
    if project == "P05":
        tree = source_tree()
        if phase == "corrupt":
            tree.update(source_tree("backup"))
            tree["backup/a.txt"] = b"ABD"
        elif phase == "occupied":
            tree["restored"] = KEEP
        return tree
    if project == "P07":
        return {} if phase == "missing" else {"health.txt": READY}
    if project == "P08":
        data = {"syntax": b"A|2\nB|x\n", "duplicate": b"A|2\nA|3\n",
                "semantic": b"A|2\nB|4\n"}.get(phase, ORDERS)
        tree = {"orders.txt": transport(label, data)}
        if phase == "fail-prior":
            tree["result.txt"] = transport(label, TOTAL)
        elif phase == "conflict":
            tree["result.txt"] = KEEP
        return tree
    return {}


def allowed_names(project):
    names = set()
    for phase in PHASES[project]:
        names.update(fixtures(project, phase, "Bash"))
    if project == "P01":
        names.update(workspace_tree())
    if project == "P05":
        names.update(source_tree("backup"))
        names.update(source_tree("restored"))
    if project == "P08":
        names.update(("stage.txt", "result.txt"))
    return frozenset(names)


class ProjectTree:
    """Private project subtree within inherited Lab; guard before descent/read.

    Remember observed identities. No arbitrary names adopted, no hostile
    concurrent-writer guarantee. Runtime caches and atime remain excluded.
    """
    def __init__(self, lab, project, inputs):
        self.lab = lab
        self.allowed = allowed_names(project)
        possible = dict(inputs)
        if project == "P01" and "output" not in inputs:
            possible.update(workspace_tree())
        elif project == "P05" and "restored" not in inputs:
            possible.update(source_tree("backup"))
            possible.update(source_tree("restored"))
            possible.update(inputs)  # retain contrast bytes/types
        elif project == "P08":
            possible.setdefault("stage.txt", TOTAL)
            possible.setdefault("result.txt", TOTAL)
        self.types = {name: data is None for name, data in possible.items()}
        self.root = lab.root / "data" / "m07"
        self.seen = {}
        lab.check()
        require(not any(self.root.parent.iterdir()), "M07 data root not empty")
        self.root.mkdir()
        self.root_id = identity(self.root, True)
        for name, data in sorted(inputs.items(), key=lambda x: (x[0].count("/"), x[0])):
            require(name in self.allowed, "unexpected M07 input")
            path = self.root / name
            if data is None:
                path.mkdir()
            else:
                exclusive(path, data)
        self.expect(inputs)

    def snapshot(self):
        for path, expected in self.lab.dirs.items():
            require(identity(path, True) == expected, "M07 ancestor replaced")
        require(identity(self.root, True) == self.root_id, "M07 root replaced")
        require({p.name for p in self.root.parent.iterdir()} == {"m07"},
                "unexpected M07 data sibling")
        result = {}

        def visit(path, name, directory):
            info = path.lstat()
            current = identity(path, directory)
            require(self.seen.setdefault(name, current) == current, "M07 entry replaced")
            data = None
            if not directory:
                require(info.st_size <= 65536, "M07 fixture size bound")
                data = path.read_bytes()
                require(len(data) == info.st_size and identity(path) == current,
                        "M07 fixture changed during read")
            result[name] = (data, current, info.st_mtime_ns, info.st_ctime_ns,
                            info.st_mode, getattr(info, "st_file_attributes", 0))
            if directory:
                for child in path.iterdir():
                    key = name + "/" + child.name if name else child.name
                    require(key in self.allowed and key in self.types, "unexpected M07 path")
                    directory = self.types[key]
                    require(stat.S_ISDIR(child.lstat().st_mode) == directory,
                            "M07 unexpected entry type")
                    visit(child, key, directory)
        visit(self.root, "", True)
        self.lab.check()
        return result

    def expect(self, expected):
        actual = self.snapshot()
        require({key: value[0] for key, value in actual.items() if key} == expected,
                "M07 exact tree or byte mismatch")
        return actual


@contextmanager
def project_lab(project, inputs):
    lab = Lab()
    tree = ProjectTree(lab, project, inputs)
    try:
        yield lab, tree
    finally:
        # Unknown paths/replacements block automatic deletion.
        tree.snapshot()
        lab.close()


def unchanged(before, after, root_mutation=False, additions=False):
    if not additions:
        require(set(before) == set(after), "M07 unexpected inventory change")
    require(all(key in after and after[key] == value for key, value in before.items()
                if key or not root_mutation), "M07 prior state changed")


# All bodies and arguments are fixed. The independent tree preflight proves
# the exact initial inventory/type before each invocation; native decisions
# and outputs below still inspect actual fixtures, not Python-generated outputs.
POSIX_CODE = {
    "P01": r"""
if [ -e output ] && [ ! -d output ]; then exit 2; fi
if [ -d input ] && [ -d output ] && [ -d logs ]; then
    /usr/bin/cmp -s "input/demo report.txt" ../../work/m07-ref.txt || exit 2
    printf '%s\n' unchanged; exit 0
fi
for p in input output logs; do [ ! -e "$p" ] || exit 2; done
/bin/mkdir input output logs || exit 9
(set -C; printf '%s' READY > "input/demo report.txt") || exit 9
/usr/bin/cmp -s "input/demo report.txt" ../../work/m07-ref.txt || exit 9
printf '%s\n' created; exit 0
""",
    "P02": r"""
count=0
for p in data/*; do
    [ -f "$p" ] || exit 2
    n=$(/usr/bin/wc -c < "$p") || exit 9
    case "$p" in
      data/a.txt) [ "$n" -eq 1 ] || exit 2;;
      'data/demo report.txt') [ "$n" -eq 3 ] || exit 2;;
      *) exit 2;;
    esac
    count=$((count+1))
done
[ "$count" -eq 2 ] || exit 2
for p in data/*; do
    n=$(/usr/bin/wc -c < "$p") || exit 9
    printf '%s|%d\n' "$p" "$n"
done
printf 'count=%d\n' "$count"; exit 0
""",
    "P03": r"""
[ "$M07_PRIVATE" = DO-NOT-REPORT ] || exit 9
[ "$M07_MODE" = demo ] || { printf '%s\n' missing-mode >&2; exit 2; }
[ "${M07_REGION+x}" != x ] || exit 9
printf 'M07_MODE=%s\n' "$M07_MODE"
printf '%s\n' M07_REGION=ABSENT; exit 0
""",
    "P04": r"""
/usr/bin/awk -F '|' '
$0 !~ /^(INFO|WARN|ERROR)[|][a-z_]+$/ { bad=1; next }
{ n[$1]++ }
END {
    if (bad) { print "syntax"; exit 2 }
    if (n["INFO"]!=2 || n["WARN"]!=1 || n["ERROR"]!=1) { print "semantic"; exit 2 }
    printf "INFO=%d\nWARN=%d\nERROR=%d\n", n["INFO"], n["WARN"], n["ERROR"]
}' events.log
exit $?
""",
    "P05": r"""
if [ -e restored ] && [ ! -d restored ]; then exit 2; fi
if [ ! -e backup ]; then
    [ ! -e restored ] || exit 2
    /bin/mkdir backup || exit 9
    /bin/cp source/a.txt backup/a.txt || exit 9
    /bin/cp "source/demo report.txt" "backup/demo report.txt" || exit 9
fi
for p in a.txt 'demo report.txt'; do
    /usr/bin/cmp -s "source/$p" "backup/$p"; rc=$?
    [ "$rc" -ne 1 ] || exit 2
    [ "$rc" -eq 0 ] || exit 9
done
if [ ! -e restored ]; then
    /bin/mkdir restored || exit 9
    /bin/cp backup/a.txt restored/a.txt || exit 9
    /bin/cp "backup/demo report.txt" "restored/demo report.txt" || exit 9
fi
for p in a.txt 'demo report.txt'; do
    /usr/bin/cmp -s "source/$p" "restored/$p" || exit 9
done
printf '%s\n' verified; exit 0
""",
    "P06": r"""if [ "$#" -eq 1 ] && [ "$1" = demo ]; then
    printf '%s\n' 'result=DEMO'
    exit 0
fi
printf '%s\n' 'error=invalid-input' >&2
exit 7
""",
    "P07": r"""
[ -f health.txt ] || exit 2
/usr/bin/uname -s || exit 9
printf '%s\n' "${BASH_VERSION:-$ZSH_VERSION}"
pwd -P || exit 9
command -v sh || exit 9
/bin/cat health.txt || exit 9
printf '\n'; exit 0
""",
    "P08": r"""
total=$(/usr/bin/awk -F '|' '
$0 !~ /^[AB][|][0-9]$/ { bad=1; next }
{ seen[$1]++; total+=$2 }
END { if (bad || NR!=2 || seen["A"]!=1 || seen["B"]!=1) exit 2; print total }
' orders.txt)
rc=$?
[ "$rc" -eq 0 ] || exit "$rc"
[ "$total" = 5 ] || exit 2
if [ -e result.txt ]; then
    /usr/bin/cmp -s result.txt ../../work/m07-ref.txt || exit 2
    if [ "$1" = normal ]; then /bin/cat result.txt || exit 9; exit 0; fi
fi
[ ! -e stage.txt ] || exit 9
(set -C; printf 'total=%s\n' "$total" > stage.txt) || exit 9
/usr/bin/cmp -s stage.txt ../../work/m07-ref.txt || exit 9
/bin/cat stage.txt || exit 9
if [ "$1" = inject ]; then
    /bin/rm stage.txt || exit 9
    printf '%s\n' injected >&2; exit 7
fi
[ ! -e result.txt ] || exit 9
/bin/mv stage.txt result.txt || exit 9
/usr/bin/cmp -s result.txt ../../work/m07-ref.txt || exit 9
/bin/cat result.txt || exit 9; exit 0
""",
}

CMD_CODE = {
    "P01": r"""
if exist output if not exist output\. exit /b 2
if exist input\. if exist output\. if exist logs\. goto repeat
if exist input exit /b 2
if exist output exit /b 2
if exist logs exit /b 2
md input output logs
if errorlevel 1 exit /b 9
<nul set /p "=READY" >"input\demo report.txt"
fc.exe /b "input\demo report.txt" ..\..\work\m07-ref.txt >nul
if errorlevel 1 exit /b 9
echo created
exit /b 0
:repeat
fc.exe /b "input\demo report.txt" ..\..\work\m07-ref.txt >nul
if errorlevel 1 exit /b 2
echo unchanged
exit /b 0
""",
    "P02": r"""
rem Validate all observed fixture files before any report or exit.
set "invalid="
set /a count=0
for %%F in (data\*) do (
    set /a count+=1
    if not "%%~nxF"=="a.txt" if not "%%~nxF"=="demo report.txt" set "invalid=1"
    if "%%~nxF"=="a.txt" if not "%%~zF"=="1" set "invalid=1"
    if "%%~nxF"=="demo report.txt" if not "%%~zF"=="3" set "invalid=1"
)
if defined invalid exit /b 2
if not "%count%"=="2" exit /b 2
for /f "delims=" %%F in ('dir /b /a-d /on data') do (
    for %%I in ("data\%%F") do echo data/%%F^|%%~zI
)
echo count=%count%
exit /b 0
""",
    "P03": r"""
if not "%M07_PRIVATE%"=="DO-NOT-REPORT" exit /b 9
if not "%M07_MODE%"=="demo" (
    >&2 echo missing-mode
    exit /b 2
)
if defined M07_REGION exit /b 9
echo M07_MODE=%M07_MODE%
echo M07_REGION=ABSENT
exit /b 0
""",
    "P04": r"""
findstr.exe /r /x /v /c:"INFO|[a-z_][a-z_]*" /c:"WARN|[a-z_][a-z_]*" /c:"ERROR|[a-z_][a-z_]*" events.log >nul
if errorlevel 2 exit /b 9
if not errorlevel 1 goto syntax
set /a INFO=0,WARN=0,ERROR=0,rows=0
set physical=
for /f "tokens=1" %%N in ('find.exe /v /c "" ^<events.log') do set "physical=%%N"
if not defined physical exit /b 9
for /f "tokens=1 delims=|" %%L in (events.log) do (
    if "%%L"=="INFO" set /a INFO+=1
    if "%%L"=="WARN" set /a WARN+=1
    if "%%L"=="ERROR" set /a ERROR+=1
    set /a rows+=1
)
if not "%physical%"=="%rows%" goto syntax
if not "%INFO%"=="2" goto semantic
if not "%WARN%"=="1" goto semantic
if not "%ERROR%"=="1" goto semantic
echo INFO=%INFO%
echo WARN=%WARN%
echo ERROR=%ERROR%
exit /b 0
:syntax
echo syntax
exit /b 2
:semantic
echo semantic
exit /b 2
""",
    "P05": r"""
if exist restored if not exist restored\. exit /b 2
if exist backup\. goto checkbackup
if exist restored exit /b 2
if exist backup exit /b 2
md backup
if errorlevel 1 exit /b 9
copy /b source\a.txt backup\a.txt >nul
if errorlevel 1 exit /b 9
copy /b "source\demo report.txt" "backup\demo report.txt" >nul
if errorlevel 1 exit /b 9
:checkbackup
for %%F in (a.txt "demo report.txt") do (
    fc.exe /b "source\%%~F" "backup\%%~F" >nul
    if errorlevel 2 exit /b 9
    if errorlevel 1 exit /b 2
)
if exist restored\. goto checkrestored
md restored
if errorlevel 1 exit /b 9
copy /b backup\a.txt restored\a.txt >nul
if errorlevel 1 exit /b 9
copy /b "backup\demo report.txt" "restored\demo report.txt" >nul
if errorlevel 1 exit /b 9
:checkrestored
for %%F in (a.txt "demo report.txt") do (
    fc.exe /b "source\%%~F" "restored\%%~F" >nul
    if errorlevel 1 exit /b 9
)
echo verified
exit /b 0
""",
    "P06": r"""if "%~1"=="demo" if "%~2"=="" (
    echo result=DEMO
    exit /b 0
)
>&2 echo error=invalid-input
exit /b 7
""",
    "P07": r"""
if not exist health.txt exit /b 2
echo Windows
for /f "delims=" %%V in ('ver') do echo %%V
cd
where.exe $PATH:cmd.exe
if errorlevel 1 exit /b 9
type health.txt
if errorlevel 1 exit /b 9
echo(
exit /b 0
""",
    "P08": r"""
findstr.exe /r /x /v /c:"A|[0-9]" /c:"B|[0-9]" orders.txt >nul
if errorlevel 2 exit /b 9
if not errorlevel 1 exit /b 2
set /a aCount=0,bCount=0,total=0,rows=0
set physical=
for /f "tokens=1" %%N in ('find.exe /v /c "" ^<orders.txt') do set "physical=%%N"
if not defined physical exit /b 9
for /f "tokens=1,2 delims=|" %%A in (orders.txt) do (
    if "%%A"=="A" set /a aCount+=1
    if "%%A"=="B" set /a bCount+=1
    set /a total+=%%B
    set /a rows+=1
)
if not "%physical%"=="%rows%" exit /b 2
if not "%rows%"=="2" exit /b 2
if not "%aCount%"=="1" exit /b 2
if not "%bCount%"=="1" exit /b 2
if not "%total%"=="5" exit /b 2
if not exist result.txt goto stage
fc.exe /b result.txt ..\..\work\m07-ref.txt >nul
if errorlevel 1 exit /b 2
if "%~1"=="inject" goto stage
type result.txt
if errorlevel 1 exit /b 9
exit /b 0
:stage
if exist stage.txt exit /b 9
>stage.txt echo total=%total%
fc.exe /b stage.txt ..\..\work\m07-ref.txt >nul
if errorlevel 1 exit /b 9
type stage.txt
if errorlevel 1 exit /b 9
if "%~1"=="inject" goto injected
if exist result.txt exit /b 9
move stage.txt result.txt >nul
if errorlevel 1 exit /b 9
fc.exe /b result.txt ..\..\work\m07-ref.txt >nul
if errorlevel 1 exit /b 9
type result.txt
if errorlevel 1 exit /b 9
exit /b 0
:injected
del /q stage.txt
if exist stage.txt exit /b 9
>&2 echo injected
exit /b 7
""",
}

PS_CODE = {
    "P01": r"""
if ((Test-Path -LiteralPath output) -and -not (Test-Path -LiteralPath output -PathType Container)) { exit 2 }
if ((Test-Path -LiteralPath input -PathType Container) -and
    (Test-Path -LiteralPath output -PathType Container) -and
    (Test-Path -LiteralPath logs -PathType Container)) {
    if (-not (Same 'input/demo report.txt' '../../work/m07-ref.txt')) { exit 2 }
    'unchanged'; exit 0
}
foreach ($p in @('input','output','logs')) { if (Test-Path -LiteralPath $p) { exit 2 } }
foreach ($p in @('input','output','logs')) { $null = New-Item -ItemType Directory -Path $p }
Write-New 'input/demo report.txt' 'READY'
if (-not (Same 'input/demo report.txt' '../../work/m07-ref.txt')) { exit 9 }
'created'; exit 0
""",
    "P02": r"""
$items = @(Get-ChildItem -LiteralPath data -Force | Sort-Object Name)
if ($items.Count -ne 2) { exit 2 }
foreach ($item in $items) {
    if ($item.PSIsContainer) { exit 2 }
    if ($item.Name -ceq 'a.txt') { if ($item.Length -ne 1) { exit 2 } }
    elseif ($item.Name -ceq 'demo report.txt') { if ($item.Length -ne 3) { exit 2 } }
    else { exit 2 }
}
foreach ($item in $items) { 'data/' + $item.Name + '|' + $item.Length }
'count=' + $items.Count; exit 0
""",
    "P03": r"""
if ($env:M07_PRIVATE -cne 'DO-NOT-REPORT') { exit 9 }
if ($env:M07_MODE -cne 'demo') { [Console]::Error.WriteLine('missing-mode'); exit 2 }
if (Test-Path -LiteralPath Env:M07_REGION) { exit 9 }
'M07_MODE=' + $env:M07_MODE
'M07_REGION=ABSENT'; exit 0
""",
    "P04": r"""
$n = @{ INFO=0; WARN=0; ERROR=0 }
foreach ($line in @(Get-Content -LiteralPath events.log)) {
    if ($line -cnotmatch '^(INFO|WARN|ERROR)[|][a-z_]+$') { 'syntax'; exit 2 }
    $n[$Matches[1]]++
}
if ($n.INFO -ne 2 -or $n.WARN -ne 1 -or $n.ERROR -ne 1) { 'semantic'; exit 2 }
'INFO=' + $n.INFO
'WARN=' + $n.WARN
'ERROR=' + $n.ERROR
exit 0
""",
    "P05": r"""
if ((Test-Path -LiteralPath restored) -and -not (Test-Path -LiteralPath restored -PathType Container)) { exit 2 }
if (-not (Test-Path -LiteralPath backup)) {
    if (Test-Path -LiteralPath restored) { exit 2 }
    $null = New-Item -ItemType Directory -Path backup
    foreach ($p in @('a.txt','demo report.txt')) { Copy-Item -LiteralPath "source/$p" -Destination "backup/$p" }
}
foreach ($p in @('a.txt','demo report.txt')) { if (-not (Same "source/$p" "backup/$p")) { exit 2 } }
if (-not (Test-Path -LiteralPath restored)) {
    $null = New-Item -ItemType Directory -Path restored
    foreach ($p in @('a.txt','demo report.txt')) { Copy-Item -LiteralPath "backup/$p" -Destination "restored/$p" }
}
foreach ($p in @('a.txt','demo report.txt')) { if (-not (Same "source/$p" "restored/$p")) { exit 9 } }
'verified'; exit 0
""",
    "P06": r"""param([string]$Mode)
if ($args.Count -eq 0 -and $Mode -ceq 'demo') {
    [Console]::Out.WriteLine('result=DEMO')
    exit 0
}
[Console]::Error.WriteLine('error=invalid-input')
exit 7
""",
    "P07": r"""
if (-not (Test-Path -LiteralPath health.txt -PathType Leaf)) { exit 2 }
if ([Environment]::OSVersion.Platform -ne [PlatformID]::Win32NT) { exit 9 }
'Windows'
$PSVersionTable.PSVersion.ToString()
(Get-Location).ProviderPath
$t = @(Get-Command cmd.exe -CommandType Application -ErrorAction Stop)
if ($t.Count -ne 1) { exit 9 }
$t[0].Source
[Console]::WriteLine((Get-Content -LiteralPath health.txt -Raw))
exit 0
""",
    "P08": r"""
$n = @{ A=0; B=0 }; $total = 0; $rows = 0
foreach ($line in @(Get-Content -LiteralPath orders.txt)) {
    if ($line -cnotmatch '^([AB])[|]([0-9])$') { exit 2 }
    $n[$Matches[1]]++; $total += [int]$Matches[2]; $rows++
}
if ($rows -ne 2 -or $n.A -ne 1 -or $n.B -ne 1 -or $total -ne 5) { exit 2 }
if (Test-Path -LiteralPath result.txt) {
    if (-not (Same 'result.txt' '../../work/m07-ref.txt')) { exit 2 }
    if ($args[0] -ceq 'normal') { Get-Content -LiteralPath result.txt; exit 0 }
}
if (Test-Path -LiteralPath stage.txt) { exit 9 }
Write-New 'stage.txt' ("total=" + $total + [char]10)
if (-not (Same 'stage.txt' '../../work/m07-ref.txt')) { exit 9 }
Get-Content -LiteralPath stage.txt
if ($args[0] -ceq 'inject') {
    Remove-Item -LiteralPath stage.txt
    [Console]::Error.WriteLine('injected')
    exit 7
}
if (Test-Path -LiteralPath result.txt) { exit 9 }
Move-Item -LiteralPath stage.txt -Destination result.txt
if (-not (Same 'result.txt' '../../work/m07-ref.txt')) { exit 9 }
Get-Content -LiteralPath result.txt
exit 0
""",
}

PYTHON_APP = b"""import sys

if sys.argv[1:] == ["demo"]:
    print("result=DEMO")
    raise SystemExit(0)
print("error=invalid-input", file=sys.stderr)
raise SystemExit(7)
"""

PS_HELPERS = r"""
function Same([string]$a, [string]$b) {
    (Get-FileHash -LiteralPath $a -Algorithm SHA256).Hash -ceq (Get-FileHash -LiteralPath $b -Algorithm SHA256).Hash
}
function Write-New([string]$name, [string]$value) {
    $path = Join-Path (Get-Location).ProviderPath $name
    $bytes = [Text.Encoding]::ASCII.GetBytes($value)
    $stream = [IO.File]::Open($path, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write)
    try { $stream.Write($bytes, 0, $bytes.Length) } finally { $stream.Dispose() }
}
"""


def script_spec(label, project):
    require(label in LABELS and project in PROJECTS, "unknown M07 script")
    if label in POSIX:
        body = POSIX_CODE[project]
        if project != "P06":
            body = 'cd ../data/m07 || exit 9\n' + body
        suffix = ".sh"
    elif label == "CMD":
        body = "@echo off\nsetlocal EnableExtensions DisableDelayedExpansion\nset ERRORLEVEL=\n"
        if project != "P06":
            body += 'cd /d ..\\data\\m07\nif errorlevel 1 exit /b 9\n'
        body = (body + CMD_CODE[project]).replace("\n", "\r\n")
        suffix = ".cmd"
    else:
        body = PS_CODE[project]
        if project != "P06":
            body = ("$ErrorActionPreference = 'Stop'\n$env:PSModulePath = $env:M04_MODULES\n"
                    "Set-Location -LiteralPath '../data/m07'\n" + PS_HELPERS + body)
        suffix = ".ps1"
    return "m07-" + project.lower() + suffix, body.encode("ascii")


def put_script(lab, name, content):
    allowed = {script_spec(label, project)[0] for label in LABELS for project in PROJECTS}
    allowed.add("m07-app.py")
    require(name in allowed and name not in lab.files, "unexpected M07 script")
    lab.check()
    path = lab.work / name
    exclusive(path, content)
    lab.files[name] = (identity(path), content)
    lab.check()


def argv_for(label, executable, project, phase):
    require(project in PHASES and phase in PHASES[project], "unknown M07 phase")
    name, _ = script_spec(label, project)
    args = (["bad" if phase == "bad" else "demo"] if project == "P06" else
            ["inject" if phase in ("fail-absent", "fail-prior") else "normal"]
            if project == "P08" else [])
    if label == "CMD":
        return [str(executable), "/d", "/e:on", "/v:off", "/s", "/c", name, *args]
    if label in PS:
        return [str(executable), "-NoProfile", "-NonInteractive", "-File", ".\\" + name, *args]
    prefix = ["--noprofile", "--norc"] if label == "Bash" else ["-f"]
    return [str(executable), *prefix, "./" + name, *args]


def verify_tools(label, project):
    if label in POSIX:
        tools = {
            "P01": ("/bin/mkdir", "/usr/bin/cmp"), "P02": ("/usr/bin/wc",),
            "P03": (), "P04": ("/usr/bin/awk",),
            "P05": ("/bin/mkdir", "/bin/cp", "/usr/bin/cmp"), "P06": (),
            "P07": ("/usr/bin/uname", "/bin/sh", "/bin/cat"),
            "P08": ("/usr/bin/awk", "/usr/bin/cmp", "/bin/cat", "/bin/rm", "/bin/mv"),
        }[project]
        for tool in tools:
            verified_executable(tool)
    elif label == "CMD":
        tools = {"P01": ("fc.exe",), "P02": (), "P03": (),
                 "P04": ("findstr.exe", "find.exe"), "P05": ("fc.exe",),
                 "P06": (), "P07": ("where.exe", "cmd.exe"),
                 "P08": ("findstr.exe", "find.exe", "fc.exe")}[project]
        for tool in tools:
            verified_executable(system_root() / "System32" / tool)


def version_of(result):
    require(result.returncode == 0 and not result.stderr, "M07 version status")
    match = VERSION.search(result.stdout)
    require(match is not None, "M07 version missing")
    return match.group().decode("ascii")


def version_probe(label, executable, version_args):
    with project_lab("P06", {}) as (lab, tree):
        version = version_of(bounded([str(executable), *version_args[1:]],
                                     lab.work, environment(lab, label, executable), timeout=10))
        tree.expect({})
    print(f"M07 runtime label={label} version={version} executable=trusted-resolved", flush=True)
    return version


def check_env(label, result, missing):
    require(not any(marker in result.stdout + result.stderr
                    for marker in (b"M07_PRIVATE", b"DO-NOT-REPORT")),
            "M07 forbidden environment evidence")
    if missing:
        verify_streams(label, result, 2, stderr=("missing-mode",))
    else:
        verify_streams(label, result, 0, ("M07_MODE=demo", "M07_REGION=ABSENT"))


def log_oracle(data):
    require(data.endswith(b"\n"), "M07 log terminator")
    rows = data.replace(b"\r\n", b"\n")[:-1].split(b"\n")
    counts = {b"INFO": 0, b"WARN": 0, b"ERROR": 0}
    for row in rows:
        if not re.fullmatch(rb"(INFO|WARN|ERROR)[|][a-z_]+", row):
            return 2, ("syntax",)
        counts[row.split(b"|")[0]] += 1
    if tuple(counts.values()) != (2, 1, 1):
        return 2, ("semantic",)
    return 0, tuple(f"{key.decode('ascii')}={value}" for key, value in counts.items())


def order_oracle(data):
    require(data.endswith(b"\n"), "M07 order terminator")
    rows = data.replace(b"\r\n", b"\n")[:-1].split(b"\n")
    if (len(rows) != 2 or any(not re.fullmatch(rb"[AB][|][0-9]", row) for row in rows)
            or {row[:1] for row in rows} != {b"A", b"B"}):
        return None
    return sum(int(row[2:]) for row in rows)


def check_health(label, result, version, tree):
    require(result.returncode == 0 and not result.stderr, "M07 health status")
    rows = normalized_text(label, result.stdout)[:-1].split(b"\n")
    require(len(rows) == 5 and rows[4] == READY, "M07 health records")
    expected_os = b"Windows" if os.name == "nt" else b"Darwin" if sys.platform == "darwin" else b"Linux"
    require(rows[0] == expected_os, "M07 OS identity")
    match = VERSION.search(rows[1])
    require(match is not None and match.group().decode("ascii") == version,
            "M07 health version mismatch")
    cwd = Path(os.fsdecode(rows[2]) if label in POSIX else rows[2].decode("utf-8"))
    tool = Path(os.fsdecode(rows[3]) if label in POSIX else rows[3].decode("utf-8"))
    require(cwd.is_absolute() and identity(cwd, True) == tree.root_id, "M07 cwd identity")
    expected = "/bin/sh" if label in POSIX else system_root() / "System32/cmd.exe"
    require(verified_executable(tool) == verified_executable(expected), "M07 tool identity")
    family = {b"Windows": "windows", b"Darwin": "macos", b"Linux": "linux"}[expected_os]
    print(f"M07 P07 observed os={family} shell={label} version={version} "
          "tool=OK read=OK cwd=verified", flush=True)


def invoke(lab, tree, label, executable, project, phase):
    name, data = script_spec(label, project)
    require(lab.files.get(name, (None, None))[1] == data, "M07 script missing")
    tree.snapshot()
    before_work = work_snapshot(lab)
    parent = dict(os.environ)
    env = environment(lab, label, executable)
    if project == "P03":
        env["M07_PRIVATE"] = "DO-NOT-REPORT"
        if phase != "missing":
            env["M07_MODE"] = "demo"
    verify_tools(label, project)
    print(f"M07 phase-start label={label} project={project} phase={phase}", flush=True)
    result = bounded(argv_for(label, executable, project, phase), lab.work, env, timeout=10)
    require(dict(os.environ) == parent, "M07 parent environment changed")
    tree.snapshot()
    require(work_snapshot(lab) == before_work, "M07 script/work mutation")
    print(f"M07 native label={label} project={project} phase={phase} status={result.returncode}",
          flush=True)
    return result


def verify_phase(label, project, phase, tree, inputs, before, result, version):
    expected = dict(inputs)
    mutates = additions = False
    if project == "P01":
        if phase == "conflict":
            verify_streams(label, result, 2)
        else:
            expected = workspace_tree()
            verify_streams(label, result, 0, ("created" if phase == "create" else "unchanged",))
            mutates = additions = phase == "create"
    elif project == "P02":
        if phase in ("good", "repeat"):
            verify_streams(label, result, 0, ("data/a.txt|1", "data/demo report.txt|3", "count=2"))
        else:
            verify_streams(label, result, 2)
    elif project == "P03":
        check_env(label, result, phase == "missing")
    elif project == "P04":
        status, records = log_oracle(inputs["events.log"])
        require(status == (0 if phase in ("good", "repeat") else 2), "M07 log fixture contrast")
        verify_streams(label, result, status, records)
    elif project == "P05":
        if phase in ("corrupt", "occupied"):
            verify_streams(label, result, 2)
        else:
            expected.update(source_tree("backup"))
            expected.update(source_tree("restored"))
            verify_streams(label, result, 0, ("verified",))
            mutates = additions = phase == "copy"
    elif project == "P06":
        if phase == "bad":
            verify_streams(label, result, 7, stderr=("error=invalid-input",))
        else:
            verify_streams(label, result, 0, ("result=DEMO",))
    elif project == "P07":
        if phase == "missing":
            verify_streams(label, result, 2)
        else:
            check_health(label, result, version, tree)
    else:
        total = order_oracle(inputs["orders.txt"])
        if phase in ("syntax", "duplicate", "semantic", "conflict"):
            require(total == {"syntax": None, "duplicate": None, "semantic": 6, "conflict": 5}[phase],
                    "M07 pipeline contrast fixture")
            verify_streams(label, result, 2)
        elif phase in ("fail-absent", "fail-prior"):
            require(total == 5, "M07 injected input")
            verify_streams(label, result, 7, ("total=5",), ("injected",))
            mutates = True  # transient stage create/remove
        else:
            require(total == 5, "M07 total oracle")
            expected["result.txt"] = transport(label, TOTAL)
            verify_streams(label, result, 0, ("total=5", "total=5") if phase == "publish" else ("total=5",))
            mutates = additions = phase == "publish"
    after = tree.expect(expected)
    unchanged(before, after, root_mutation=mutates, additions=additions)
    return expected


def run_case(label, executable, project, version):
    phases = PHASES[project]
    groups = [(phases[0], "repeat")] + [(p,) for p in phases[1:] if p != "repeat"]
    for group in groups:
        inputs = fixtures(project, group[0], label)
        with project_lab(project, inputs) as (lab, tree):
            put_script(lab, *script_spec(label, project))
            if project == "P01":
                lab.add("m07-ref.txt", READY)
            elif project == "P08":
                lab.add("m07-ref.txt", transport(label, TOTAL))
            for phase in group:
                before = tree.expect(inputs)
                result = invoke(lab, tree, label, executable, project, phase)
                inputs = verify_phase(label, project, phase, tree, inputs, before, result, version)
    evidence = {
        "P01": "native-created,exact-tree-bytes,repeat-no-write,conflict-preserved",
        "P02": "observed-path-size-count,ordered-repeat,missing-extra-size-rejected",
        "P03": "child-allowlist,missing-mode,forbidden-absent,parent-unchanged",
        "P04": "native-grammar-count,syntax-blank-semantic-rejected,source-unchanged",
        "P05": "native-copy-restore,binary-oracle,same-size-corrupt-occupied-rejected,repeat",
        "P06": "shell-only,exact-streams,exit-0-7,reaped,repeat",
        "P07": "os-version,cwd-tool-identity,read-ready,missing,read-only",
        "P08": "actual-sum,staged-read,verified-publication,repeat-no-write,"
               "syntax-duplicate-total-conflict-rejected,stage-failure-absent-prior",
    }[project]
    print(f"M07 {label} {project} evidence={evidence},exact-state,cleanup", flush=True)


def python_supplement():
    label = "CMD" if os.name == "nt" else "Bash"
    executable = verified_executable(Path(sys.executable))
    with project_lab("P06", {}) as (lab, tree):
        put_script(lab, "m07-app.py", PYTHON_APP)
        env = environment(lab, label, shell_runtime(label))
        before = work_snapshot(lab)
        version = version_of(bounded([str(executable), "-I", "-B", "--version"],
                                     lab.work, env, timeout=10))
        print(f"M07 supplemental runtime=Python version={version}", flush=True)
        for phase in PHASES["P06"]:
            result = bounded([str(executable), "-I", "-B", "m07-app.py",
                              "bad" if phase == "bad" else "demo"],
                             lab.work, env, timeout=10)
            if phase == "bad":
                verify_streams(label, result, 7, stderr=("error=invalid-input",))
            else:
                verify_streams(label, result, 0, ("result=DEMO",))
            require(work_snapshot(lab) == before, "M07 Python work mutation")
            tree.expect({})
            print(f"M07 supplemental project=P06 phase={phase} status={result.returncode}",
                  flush=True)
    print("M07 supplemental P06 Python: VERIFIED", flush=True)


def run():
    matrix = cases(sys.platform)
    planned = sum(len(required_projects(sys.platform, label)) for label, _, _ in matrix)
    verified = failures = supplemental = 0
    for label, _, version_args in matrix:
        projects = required_projects(sys.platform, label)
        for project in PROJECTS:
            if project not in projects:
                print(f"M07 {label} {project}: DOCUMENTARY no native credit", flush=True)
        try:
            executable = shell_runtime(label)
            version = version_probe(label, executable, version_args)
        except Exception:
            print(f"M07 {label}: HOLD trusted runtime or version", flush=True)
            failures += len(projects)
            continue
        for project in projects:
            print(f"M07 {label} {project}: START", flush=True)
            try:
                run_case(label, executable, project, version)
            except Exception:
                print(f"M07 {label} {project}: FAILED guarded scenario or cleanup", flush=True)
                failures += 1
            else:
                verified += 1
                print(f"M07 {label} {project}: VERIFIED", flush=True)
    try:
        python_supplement()
    except Exception:
        print("M07 supplemental P06 Python: FAILED guarded scenario or cleanup", flush=True)
    else:
        supplemental = 1
    print(f"M07 summary: planned={planned}; required_native={planned}; verified={verified}; "
          f"failed_or_hold={failures}; supplemental_python={supplemental}/1", flush=True)
    return verified == planned and failures == 0 and supplemental == 1


if __name__ == "__main__":
    raise SystemExit(0 if run() else 1)
