# PATH and resolution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain executable discovery and PATH precedence

## Prerequisites

[Environment variables](../environment/README.md)

## Concepts

PATH lists search directories, not executable identities. POSIX uses colon and Windows semicolon; built-ins, functions, aliases, current directory, extensions and caches can affect resolution. A full path selects a specific file.

## Examples

Use two verified disposable directories first and second with an executable m03-probe on POSIX or m03-probe.cmd on Windows, printing first and second respectively. Only inside a child shell, set PATH to those two absolute directories in that order; reverse the order in a new child. Inspect resolution before invocation. Windows where.exe is a system tool; use its verified absolute path if it is outside the restricted PATH.

POSIX: `command -v m03-probe`; CMD: `where.exe m03-probe.cmd`; PowerShell: `Get-Command m03-probe.cmd -CommandType Application`.

POSIX: `m03-probe`; CMD: `m03-probe.cmd`; PowerShell: `& 'm03-probe.cmd'`.

[Fixed evidence scope](../../../docs/specs/environment-configuration/README.md).

## Expected results

The fixture executable prints first, then second with reversed order. Lookup output depends on the lab path; the CI tests actual execution, not a particular absolute display path.

## Common errors

Never append an untrusted directory to persistent PATH or assume a successful lookup means the intended executable was chosen.

## Safety

Use only a new verified disposable child environment; never inspect real secrets, personal profile/history files or persist settings. Close the child to discard process changes. Do not elevate. Fixed CI cases are separate from instructional examples; no Git Bash, WSL, emulator or interactive-history certification.

## Guided activity

Predict both resolutions, inspect the chosen path, and compare a full-path invocation with name-based resolution.

## Summary

Precedence matters; check the actual selected executable.

## Navigation

[Guide](../../../README.md) · [Environment variables](../environment/README.md) · [Variables and scope](../variable-scope/README.md)
