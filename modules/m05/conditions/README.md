# Conditionals

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Express decisions with explicit conditions and status checks

## Prerequisites

[Arguments and input](../script-arguments/README.md)

## Concepts

A condition chooses a branch. POSIX tests return status; CMD compares values or tests errorlevel; PowerShell expressions evaluate booleans. A nonzero status is not a printed number, and CMD `if errorlevel 2` means at least 2.

## Examples

Use a new, empty, private training workspace and a dedicated non-elevated shell. Follow the safe-workspace and disposable-environment lessons; verify the absolute path, all parent components and trusted interpreter. Save only the fixed script below as a new regular, single-link file with ASCII text, LF for POSIX and CRLF for CMD; PowerShell may use ASCII with CRLF. Invoke it from its matching trusted interpreter in a separate noninteractive process without personal profiles or AutoRun, wait for completion and inspect status immediately. Do not change execution policy; if policy or preconditions prevent execution, read the example only. These are instructional examples, not native M05 evidence. The future representative tests are specified in [M05 specification](../../../docs/specs/shell-scripting-automation/README.md). [Safe workspace](../../m00/safe-workspace/README.md) · [Disposable environment](../../m03/environment/README.md)

Use a fixed value `ready` in the script below, then create a separate new copy with only the literal changed to `pending`. Both branches are normal decisions, not execution failures.

Bash / Zsh:

```bash
state=ready
if [ "$state" = ready ]; then
  printf '%s\n' 'process'
else
  printf '%s\n' 'skip'
fi
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
set "state=ready"
if "%state%"=="ready" (echo process) else (echo skip)
exit /b 0
```

PowerShell 5.1 / 7:

```powershell
$state = 'ready'
if ($state -ceq 'ready') { Write-Output 'process' }
else { Write-Output 'skip' }
exit 0
```

## Expected results

Ready prints `process`; pending prints `skip`; both exit zero. A successful negative decision is different from a failed command.

## Common errors

Do not compare the string true with a shell status. In CMD avoid stale percent expansion inside blocks; PowerShell `$?` and `$LASTEXITCODE` have different meanings. Use explicit comparisons rather than truthiness of nonempty strings.

## Safety

Never execute untrusted scripts, interpolate data as commands, use real secrets, elevate or change system settings. Stop on unexpected output, status, file type or path; clean up only verified owned files, not unknown entries. Manual checks are not atomic against hostile concurrent replacement.

## Guided activity

Predict each branch, then explain why status zero is valid for both. Describe a separate status-2 input failure without changing the example into an error.

## Summary

Conditions describe decisions; status describes execution success or failure.

## Navigation

[Guide](../../../README.md) · [Previous: Arguments and input](../script-arguments/README.md) · [Next: Loops and iteration](../loops/README.md)
