# Functions and reuse

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Organize reusable logic with explicit inputs and results

## Prerequisites

[Loops and iteration](../loops/README.md)

## Concepts

A reusable unit should have a named purpose, explicit inputs, observable output and a status contract. POSIX functions share a shell; CMD labels and CALL subroutines are not first-class functions; PowerShell functions emit objects on the success stream. Returning data is different from returning status.

## Examples

Use a new, empty, private training workspace and a dedicated non-elevated shell. Verify the absolute path, all parent components and trusted interpreter. Save only the fixed example as a new regular, single-link script (ASCII, LF for POSIX, CRLF for CMD). Run it using the verified matching interpreter in a separate noninteractive process without personal profiles or AutoRun, wait and inspect status immediately. Do not change execution policy; if a precondition fails, read only. These examples are instructional, not native M05 evidence. See [M05 specification](../../../docs/specs/shell-scripting-automation/README.md). [Safe workspace](../../m00/safe-workspace/README.md) · [Disposable environment](../../m03/environment/README.md)

Process two fixed inputs by reusing the same named unit. The CMD call uses only literal trusted arguments because CALL reparses command text. The PowerShell function emits an event, then the script explicitly sets its process exit code. Do not treat return as a process exit.

Bash / Zsh:

```bash
report() {
  if [ "$1" = ready ]; then printf '%s\n' process
  else printf '%s\n' skip; fi
}
report ready || exit 2
report pending || exit 2
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
call :report ready
if errorlevel 1 exit /b 2
call :report pending
if errorlevel 1 exit /b 2
exit /b 0
:report
if "%~1"=="ready" (echo process) else (echo skip)
exit /b 0
```

PowerShell 5.1 / 7:

```powershell
$ErrorActionPreference = 'Stop'
function Write-Report($State) {
    if ($State -ceq 'ready') { Write-Output 'process' }
    else { Write-Output 'skip' }
}
Write-Report 'ready'
Write-Report 'pending'
exit 0
```

## Expected results

Two lines in order: `process`, then `skip`. Both calls return normally and the script exits zero. No external state is changed.

## Common errors

Do not confuse a POSIX return status with stdout, let CMD fall through into a subroutine, or assume PowerShell return numbers become process exit codes. Do not use CALL or function names supplied by untrusted input.

## Safety

Never execute untrusted scripts, interpolate data as commands, use secrets, elevate or alter system settings. Stop on unexpected status or paths; clean only verified owned artifacts. Manual path checks are not atomic against hostile replacement.

## Guided activity

Write the input/output contract in a table. Trace both calls and identify the point where the script returns success. Describe how you would handle a separate invalid input before calling the unit.

## Summary

Reuse logic with explicit inputs, result and status; shell mechanisms differ.

## Navigation

[Guide](../../../README.md) · [Previous: Loops and iteration](../loops/README.md) · [Next: Error handling](../error-handling/README.md)
