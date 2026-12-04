# Portable automation

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Separate logical intent from shell-specific implementation and test assumptions

## Prerequisites

[Scheduling concepts](../scheduling/README.md)

## Concepts

Portable automation shares a logical contract, not necessarily syntax. Specify input, output, exit status, encoding, side effects and supported environment; choose an implementation for each shell family. Linux Bash, macOS Bash/Zsh, CMD, Windows PowerShell 5.1 and PowerShell 7 are planned native contexts, not a guarantee about other versions or emulators.

## Examples

Use a new, empty, private verified workspace and dedicated non-elevated shell. Follow the safe-workspace and environment prerequisites; verify all path components and trusted absolute interpreter. Save the corresponding fixed script as a new regular single-link ASCII file, LF for POSIX and CRLF for CMD. Invoke in a separate noninteractive process without personal profiles or AutoRun, with the fixed single quoted argument `"demo report"`, wait and check status. Do not change execution policy. If conditions fail, read only. CMD accepts only the two fixed training cases below (the quoted literal and no argument); never pass arbitrary text. These snippets are instructional, not native evidence.

[M05 specification](../../../docs/specs/shell-scripting-automation/README.md) · [Safe workspace](../../m00/safe-workspace/README.md) · [Disposable environment](../../m03/environment/README.md)

Bash / Zsh:

```bash
if [ "$#" -ne 1 ] || [ "$1" != 'demo report' ]; then
  printf '%s\n' 'invalid input' >&2; exit 2
fi
printf '%s\n' 'report=ready'
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
if not "%~1"=="demo report" goto invalid
echo report=ready
exit /b 0
:invalid
>&2 echo invalid input
exit /b 2
```

PowerShell 5.1 / 7:

```powershell
if ($args.Count -ne 1 -or $args[0] -cne 'demo report') {
    [Console]::Error.WriteLine('invalid input'); exit 2
}
Write-Output 'report=ready'
exit 0
```

## Expected results

For the fixed quoted argument: one stdout line `report=ready`, empty stderr and status zero. Without an argument: empty stdout, one stderr line `invalid input` and status 2. No fixture change. Compare logical lines while recognizing platform LF/CRLF and native versus object stream differences; exact bytes and status will be checked by the later representative tests.

## Common errors

Do not copy Unix flags to Windows, assume aliases are equivalent, discard stderr or normalize away meaningful output differences. CMD percent expansion is not a safe arbitrary-input parser; PowerShell version and native argument behavior can differ. Avoid assuming every shell has the same startup or quoting rules.

## Safety

Use only fixed scripts, inputs and trusted interpreters; never execute untrusted text as commands, elevate, alter policy, contact external services or expose personal data. Stop if assumptions fail; clean only verified owned artifacts. Do not claim Git Bash, WSL or terminal emulators certified.

## Guided activity

Create a two-case contract table before execution. Compare the fixed quoted argument and missing argument in the available trusted shell only. Record environment, logical output and status without private paths; mark other environments unverified. Explain how the same task differs in syntax but shares intent. Consult the approved M05 plan for future coverage.

## Summary

Share the contract, adapt the implementation and verify assumptions per environment.

## Navigation

[Guide](../../../README.md) · [Previous: Scheduling concepts](../scheduling/README.md)
