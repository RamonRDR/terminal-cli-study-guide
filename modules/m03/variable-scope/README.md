# Variables and scope

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Distinguish shell-local and inherited variables

## Prerequisites

[PATH and resolution](../path-variable/README.md)

## Concepts

Shell-local variables are not necessarily inherited. Exported POSIX variables and PowerShell Env: values reach children; CMD set changes its process environment, while setlocal/endlocal scope changes within batch scripts. A child cannot modify its parent's environment by normal assignment.

## Examples

In a disposable shell define the fictional variables below, open a child of that shell and read M03_SHARED. In another independent clean shell repeat the read. For POSIX and PowerShell also inspect whether the unexported M03_LOCAL reached the child.

POSIX: `M03_LOCAL=local; export M03_SHARED=child`; CMD: `set M03_SHARED=child`; PowerShell: `$M03_LOCAL = 'local'; $env:M03_SHARED = 'child'`.

POSIX: `printf '%s\n' "${M03_SHARED-unset}"`; CMD: `if defined M03_SHARED (echo %M03_SHARED%) else echo unset`; PowerShell: `if (Test-Path Env:M03_SHARED) { $env:M03_SHARED } else { 'unset' }`.

[Fixed evidence scope](../../../docs/specs/environment-configuration/README.md).

## Expected results

The child sees child; local is not inherited in POSIX/PowerShell. A fresh isolated shell sees unset. CMD has no identical unexported-variable mechanism.

## Common errors

Do not assume closing a child changes its parent or that CMD setlocal is a POSIX local variable.

## Safety

Use only a new verified disposable child environment; never inspect real secrets, personal profile/history files or persist settings. Close the child to discard process changes. Do not elevate. Fixed CI cases are separate from instructional examples; no Git Bash, WSL, emulator or interactive-history certification.

## Guided activity

Draw the parent/child boundary and explain why an independent session has no marker.

## Summary

Separate local scope, inherited process environment and persistent settings.

## Navigation

[Guide](../../../README.md) · [PATH and resolution](../path-variable/README.md) · [Profiles and startup](../profiles/README.md)
