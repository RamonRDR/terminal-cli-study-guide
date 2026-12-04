# Error handling

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Handle failures without masking exit status

## Prerequisites

[Functions and reuse](../functions/README.md)

## Concepts

Failure handling preserves evidence of a failed operation. POSIX `$?` and CMD `%ERRORLEVEL%` must be captured immediately; PowerShell `$?` describes last-operation success and `$LASTEXITCODE` describes the last native program or explicit script exit, not every cmdlet. A later successful log command must not erase the earlier failure.

## Examples

Use a new, empty, private training workspace and a dedicated non-elevated shell. Verify the absolute path, all parent components and trusted interpreter. Save only the fixed example as a new regular, single-link script (ASCII, LF for POSIX, CRLF for CMD). Run it using the verified matching interpreter in a separate noninteractive process without personal profiles or AutoRun, wait and inspect status immediately. Do not change execution policy; if a precondition fails, read only. These examples are instructional, not native M05 evidence. See [M05 specification](../../../docs/specs/shell-scripting-automation/README.md). [Safe workspace](../../m00/safe-workspace/README.md) · [Disposable environment](../../m03/environment/README.md)

Simulate an intentional benign failure, not a real missing system resource. POSIX function and CMD subroutine return 7; PowerShell catches a terminating synthetic error and maps it to explicit process exit 7. The error category is fixed, not raw exception text.

Bash / Zsh:

```bash
simulate() { return 7; }
simulate
rc=$?
if [ "$rc" -ne 0 ]; then
  printf '%s\n' 'event=failed category=demo' >&2
fi
exit "$rc"
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
set "ERRORLEVEL="
call :simulate
set "rc=%ERRORLEVEL%"
if not "%rc%"=="0" >&2 echo event=failed category=demo
exit /b %rc%
:simulate
exit /b 7
```

PowerShell 5.1 / 7:

```powershell
try {
    throw 'demo failure'
} catch {
    [Console]::Error.WriteLine('event=failed category=demo')
    exit 7
}
exit 0
```

## Expected results

No stdout, one fixed diagnostic on stderr, process exit 7. A successful diagnostic write is not successful completion. The PowerShell status is an explicit mapping, not a native cmdlet exit code.

## Common errors

Do not read status after another operation, rely on POSIX errexit as a complete strategy, use a stale CMD variable within a block or assume catch handles every PowerShell nonterminating error without `-ErrorAction Stop` where applicable.

## Safety

Never execute untrusted scripts, interpolate data as commands, use secrets, elevate or alter system settings. Stop on unexpected status or paths; clean only verified owned artifacts. Manual path checks are not atomic against hostile replacement.

## Guided activity

Compare this controlled failure with the zero-status script from the first lesson. Explain how an automation caller distinguishes success and failure even if both emit a message.

## Summary

Capture or map failure immediately, emit a bounded diagnostic and preserve nonzero process status.

## Navigation

[Guide](../../../README.md) · [Previous: Functions and reuse](../functions/README.md) · [Next: Logging and observability](../logging/README.md)
