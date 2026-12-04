# Script structure

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Recognize script entry points and interpreter requirements

## Prerequisites

[Encoding and line endings](../../m02/encoding/README.md) · [Environment diagnostics](../../m03/environment-diagnostics/README.md) · [Troubleshooting workflow](../../m04/troubleshooting/README.md)

## Concepts

A script is a stored sequence executed by an interpreter. Bash/Zsh use shell syntax; CMD batch files use labels and percent expansion; PowerShell scripts use cmdlets and objects. An extension or shebang does not prove which interpreter actually ran. Explicit invocation separates the script file from the current interactive shell.

## Examples

Use a new, empty, private training workspace and a dedicated non-elevated shell. Follow the safe-workspace and disposable-environment lessons; verify the absolute path, all parent components and trusted interpreter. Save only the fixed script below as a new regular, single-link file with ASCII text, LF for POSIX and CRLF for CMD; PowerShell may use ASCII with CRLF. Invoke it from its matching trusted interpreter in a separate noninteractive process without personal profiles or AutoRun, wait for completion and inspect status immediately. Do not change execution policy; if policy or preconditions prevent execution, read the example only. These are instructional examples, not native M05 evidence. The future representative tests are specified in [M05 specification](../../../docs/specs/shell-scripting-automation/README.md). [Safe workspace](../../m00/safe-workspace/README.md) · [Disposable environment](../../m03/environment/README.md)

Save the matching example as `hello.sh`, `hello.cmd` or `hello.ps1`. Use the verified absolute Bash or Zsh executable with its no-profile startup options, verified CMD with `/d /v:off /c`, or verified PowerShell with `-NoProfile -NonInteractive -File` and the quoted verified script path. Do not source the script into your current session. On POSIX explicit interpreter invocation does not need executable permission on the script.

Bash / Zsh:

```bash
printf '%s\n' 'ready'
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
echo ready
exit /b 0
```

PowerShell 5.1 / 7:

```powershell
Write-Output 'ready'
exit 0
```

## Expected results

One line `ready`, status zero. LF or CRLF depends on the environment; a success string alone does not prove success.

## Common errors

Do not run batch syntax in Bash, assume sh means Bash, or invoke scripts by extension alone. A BOM or wrong newline can affect parsing. Do not bypass blocked PowerShell policy.

## Safety

Never execute untrusted scripts, interpolate data as commands, use real secrets, elevate or change system settings. Stop on unexpected output, status, file type or path; clean up only verified owned files, not unknown entries. Manual checks are not atomic against hostile concurrent replacement.

## Guided activity

Identify the interpreter, script path, expected line and exit status before running once. Record only those logical results, not machine paths. If unable to execute, predict the result on paper.

## Summary

A script has an explicit interpreter, a controlled entry point and an observable exit status.

## Navigation

[Guide](../../../README.md) · [Next: Arguments and input](../script-arguments/README.md)
