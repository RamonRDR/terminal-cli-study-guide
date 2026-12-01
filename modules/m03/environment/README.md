# Environment variables

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Read environment variables without disclosing secrets

## Prerequisites

[Safe practice workspace](../../m00/safe-workspace/README.md)

## Concepts

Environment variables are process-level name/value settings inherited by child processes. Names are case-sensitive on POSIX; Windows names are generally case-insensitive. A missing value differs from an empty value where the shell supports that distinction.

## Examples

Use a fresh disposable shell. The two examples read only M03_VALUE and set it to a fictional marker. Reopen the read command after setting it.

POSIX: `printf '%s\n' "${M03_VALUE-unset}"`; CMD: `if defined M03_VALUE (echo %M03_VALUE%) else echo unset`; PowerShell: `if (Test-Path Env:M03_VALUE) { $env:M03_VALUE } else { 'unset' }`.

POSIX: `M03_VALUE=fictional; export M03_VALUE`; CMD: `set M03_VALUE=fictional`; PowerShell: `$env:M03_VALUE = 'fictional'`.

[Fixed evidence scope](../../../docs/specs/environment-configuration/README.md).

## Expected results

Before definition the isolated example prints unset; afterward fictional. CMD setting an empty value removes the variable; PowerShell 5.1 and newer versions differ for empty assignments.

## Common errors

Do not confuse a shell variable with an exported environment variable or assume every shell preserves empty strings.

## Safety

Use only a new verified disposable child environment; never inspect real secrets, personal profile/history files or persist settings. Close the child to discard process changes. Do not elevate. Fixed CI cases are separate from instructional examples; no Git Bash, WSL, emulator or interactive-history certification.

## Guided activity

Compare missing and defined values; explain what a child receives.

## Summary

Inspect one known name at a time and keep values fictional.

## Navigation

[Guide](../../../README.md) · [PATH and resolution](../path-variable/README.md)
