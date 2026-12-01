# Variables and scope

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Distinguish shell-local and inherited variables

## Prerequisites

[PATH and resolution](../path-variable/README.md)

## Concepts

Shell-local variables are not necessarily inherited. Exported POSIX variables and PowerShell Env: values reach children; CMD set changes its process environment, while setlocal/endlocal scope changes within batch scripts. A child cannot modify its parent's environment by normal assignment.

## Examples

Start a disposable child with the verified setup in the [environment lesson](../environment/README.md). Reset only the named markers before assignment; never display their previous values. A previously exported POSIX variable remains exported after ordinary reassignment, so unset it first. Stop on a failed reset.

POSIX: `set +a`; `unset M03_LOCAL M03_SHARED`; CMD: `set "M03_LOCAL="`, then `set "M03_SHARED="`; PowerShell: `if (Test-Path Env:M03_LOCAL) { Remove-Item Env:M03_LOCAL -ErrorAction Stop }`, `if (Test-Path Env:M03_SHARED) { Remove-Item Env:M03_SHARED -ErrorAction Stop }`, `if (Test-Path Variable:M03_LOCAL) { Remove-Variable M03_LOCAL -ErrorAction Stop }`.

Define the fictional variables below in the child, which is the parent for the next step. Use the matching verified child-launch command from the environment lesson again (in the same verified workspace). This nested child inherits M03_SHARED; read it using the second example below. POSIX: `test "${M03_LOCAL+x}" != x` (status 0 if absent); PowerShell: `Test-Path Env:M03_LOCAL` (False). CMD has no equivalent unexported local variable. Close the nested child, then the exercise parent. From the original trusted disposable session start a separate child, repeat the reset and verify absence before the read; do not start it from the parent containing child. Verify M03_SHARED is absent without reading its value: POSIX `test "${M03_SHARED+x}" != x` (status 0); CMD `if defined M03_SHARED (echo STOP) else echo ready`; PowerShell `Test-Path Env:M03_SHARED` (False). Stop otherwise. Compare the two results.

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
