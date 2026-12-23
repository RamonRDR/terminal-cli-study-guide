# Environment Inspector: reference solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## How to use this page

Finish your own version first. This is one complete answer, not the only one: compare what it checks and what it leaves unchanged, not the wording. The script only reads; the commands below create the disposable child.

## The solution

| Shell | File | Command, from the root |
| --- | --- | --- |
| Bash | [solution.sh](solution.sh) | `bash ../solution.sh` |
| Zsh | [solution.sh](solution.sh) | `zsh ../solution.sh` |
| CMD | [solution.cmd](solution.cmd) | `cmd /d /c ..\solution.cmd` |
| Windows PowerShell 5.1 | [solution.ps1](solution.ps1) | `powershell -NoProfile -File ..\solution.ps1` |
| PowerShell 7 | [solution.ps1](solution.ps1) | `pwsh -NoProfile -File ..\solution.ps1` |

Save the script one folder above the private root, so that it never appears in the inventory. If you copy the CMD text by hand, save it with CRLF line endings. Do not change the execution policy: if it blocks the script, only read the example.

The unit tests run these exact files. CI covers Bash on Linux, and CMD, PowerShell 5.1 and PowerShell 7 on Windows. Zsh was tested only on Linux, outside CI. macOS is not verified.

## Expected results

Start the child with the fictional values. In Bash (in Zsh, use zsh):

```bash
(
    export M07_MODE=demo M07_PRIVATE=DO-NOT-REPORT
    unset M07_REGION
    bash ../solution.sh
)
```

In CMD, save these lines as run.cmd, next to solution.cmd, and run it from the root with cmd /d /c ..\run.cmd:

```bat
@echo off
setlocal
set "M07_MODE=demo"
set "M07_REGION="
set "M07_PRIVATE=DO-NOT-REPORT"
call "%~dp0solution.cmd"
```

In PowerShell, save these lines as run.ps1, next to solution.ps1, and run it from the root with pwsh -NoProfile -File ..\run.ps1 (or powershell):

```powershell
$env:M07_MODE = 'demo'
$env:M07_PRIVATE = 'DO-NOT-REPORT'
if (Test-Path -LiteralPath Env:M07_REGION) { Remove-Item -LiteralPath Env:M07_REGION }
& (Join-Path $PSScriptRoot 'solution.ps1')
exit $LASTEXITCODE
```

Every run returns status 0 and this report:

```text
M07_MODE=demo
M07_REGION=ABSENT
```

Without M07_MODE, or with another value in it, the status is 2, there is no report and stderr has only `error=mode-missing-or-invalid`. If M07_REGION exists, the second line is M07_REGION=PRESENT.

## Why it works

- It is an allowlist: the script asks for two names. A list of everything with the private parts removed would leak the first name nobody thought of.
- No unexpected value is shown. The only mode that can be printed is demo, and the region is only present or absent. If someone puts the private value in the wrong name, it still does not appear.
- Bash and Zsh distinguish absent from empty with ${NAME+x}. CMD cannot store an empty value, so there is nothing to distinguish.
- In CMD, %NAME% is pasted into the line before it is parsed, so a quote and an & in the value could run a command. !NAME! is read later, as plain text.
- The values exist only in the child, so the parent does not need to be restored.

## Evidence to submit

- Shell and version, exact command, status, stdout and stderr of every run.
- A search for M07_PRIVATE and for DO-NOT-REPORT in the saved stdout and stderr, with no match. Then the same search in a fake report that contains the value, to prove that it finds a leak.
- For the parent, only a present or absent answer for the three names, equal before and after.
- The report of a second child, identical to the first.

## Other good answers

- Setting the fixture inside the script itself, if it runs in its own child.
- Not enough: env, a bare set or Get-ChildItem Env: with a filter at the end. The complete dump already left the environment.

## Navigation

[Back to the project](../README.md)
