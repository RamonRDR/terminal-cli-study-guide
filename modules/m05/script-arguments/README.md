# Arguments and input

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Validate script arguments and handle missing inputs

## Prerequisites

[Script structure](../script-basics/README.md)

## Concepts

Arguments are positional data, not executable code. Validate cardinality and allowed values before use. POSIX uses `$#` and quoted `$1`; CMD uses batch parameters such as `%~1`; PowerShell has `$args` and named parameters. Missing and empty inputs can differ; this exercise deliberately treats both as invalid.

## Examples

Use a new, empty, private training workspace and a dedicated non-elevated shell. Follow the safe-workspace and disposable-environment lessons; verify the absolute path, all parent components and trusted interpreter. Save only the fixed script below as a new regular, single-link file with ASCII text, LF for POSIX and CRLF for CMD; PowerShell may use ASCII with CRLF. Invoke it from its matching trusted interpreter in a separate noninteractive process without personal profiles or AutoRun, wait for completion and inspect status immediately. Do not change execution policy; if policy or preconditions prevent execution, read the example only. These are instructional examples, not native M05 evidence. The future representative tests are specified in [M05 specification](../../../docs/specs/shell-scripting-automation/README.md). [Safe workspace](../../m00/safe-workspace/README.md) · [Disposable environment](../../m03/environment/README.md)

Use a new script `args.sh`, `args.cmd` or `args.ps1`. Run only with the fixed token `demo`, then without arguments. The CMD example assumes exactly these trusted inputs, not arbitrary text with metacharacters or extra arguments; it is not a general validator. POSIX and PowerShell check argument count and value.

Bash / Zsh:

```bash
if [ "$#" -ne 1 ] || [ "$1" != demo ]; then
  printf '%s\n' 'invalid input' >&2
  exit 2
fi
printf '%s\n' 'accepted'
exit 0
```

CMD:

```batch
@echo off
setlocal DisableDelayedExpansion
if not "%~1"=="demo" goto invalid
echo accepted
exit /b 0
:invalid
>&2 echo invalid input
exit /b 2
```

PowerShell 5.1 / 7:

```powershell
if ($args.Count -ne 1 -or $args[0] -cne 'demo') {
    [Console]::Error.WriteLine('invalid input')
    exit 2
}
Write-Output 'accepted'
exit 0
```

## Expected results

With `demo`: accepted on stdout, empty stderr, zero status. Missing: no stdout, invalid input on stderr, status 2. No file changes.

## Common errors

Do not confuse quoting with validation. CMD percent expansion can reintroduce metacharacters; do not pass external or user-controlled strings to this batch. Avoid unchecked defaults and printing raw input in errors.

## Safety

Never execute untrusted scripts, interpolate data as commands, use real secrets, elevate or change system settings. Stop on unexpected output, status, file type or path; clean up only verified owned files, not unknown entries. Manual checks are not atomic against hostile concurrent replacement.

## Guided activity

Make a two-row prediction table for fixed valid and missing input. Run only these cases if preconditions hold and compare stdout, stderr and status.

## Summary

Validate data before use; make a missing required input an explicit failure.

## Navigation

[Guide](../../../README.md) · [Previous: Script structure](../script-basics/README.md) · [Next: Conditionals](../conditions/README.md)
