# Profiles and startup

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Identify startup files and safe temporary changes

## Prerequisites

[Variables and scope](../variable-scope/README.md)

## Concepts

Bash login and interactive startup differ (.bash_profile, .profile, .bashrc); noninteractive Bash can use BASH_ENV. Zsh uses .zshenv and interactive .zshrc, with system startup files possible even under -f. PowerShell profiles depend on host/user; CMD /d disables AutoRun. Clean flags alone are not a security sandbox.

## Examples

Create profile.txt in a new verified disposable workspace with the single fictional line M03_PROFILE=loaded using a text editor. Inspect it as text, never execute it. The startup commands below are illustrations of flags, not a standalone safe-launch recipe. Do not run them directly from a personal session. For hands-on startup use only the verified disposable child setup in the [environment lesson](../environment/README.md), including temporary POSIX home/history and the Windows disposable training account. If unavailable, do only the text-fixture activity using a trusted existing session without opening a new interactive shell.

Before testing marker absence, remove only M03_PROFILE in the disposable child without displaying its old value. POSIX: `unset M03_PROFILE`; CMD: `set "M03_PROFILE="`; PowerShell: `if (Test-Path Env:M03_PROFILE) { Remove-Item Env:M03_PROFILE -ErrorAction Stop }`. Check absence: POSIX `test "${M03_PROFILE+x}" != x` (status 0); CMD `if defined M03_PROFILE (echo STOP) else echo ready`; PowerShell `Test-Path Env:M03_PROFILE` (False). Stop on a failed reset or unexpected presence. Clean-start flags alone do not remove inherited variables; CI uses noninteractive flags and an explicit environment.

Bash: `bash --noprofile --norc`; Zsh: `zsh -f`; CMD: `cmd.exe /d`; Windows PowerShell: `powershell.exe -NoProfile`; PowerShell 7: `pwsh -NoProfile`.

POSIX: `cat profile.txt`; CMD: `type profile.txt`; PowerShell: `Get-Content -LiteralPath profile.txt`.

[Fixed evidence scope](../../../docs/specs/environment-configuration/README.md).

## Expected results

Inspection prints M03_PROFILE=loaded. The isolated clean process has no M03_PROFILE marker. System startup configuration is not certified.

## Common errors

Do not edit a personal profile, registry AutoRun or execute downloaded startup code. NoProfile does not imply a completely empty environment.

## Safety

Use only a new verified disposable child environment; never inspect real secrets, personal profile/history files or persist settings. Close the child to discard process changes. Do not elevate. Fixed CI cases are separate from instructional examples; no Git Bash, WSL, emulator or interactive-history certification.

## Guided activity

Compare the purpose of startup files and clean flags without reading real profiles.

## Summary

Treat startup configuration as executable code; inspect fictional text in isolation.

## Navigation

[Guide](../../../README.md) · [Variables and scope](../variable-scope/README.md) · [Aliases and functions](../aliases/README.md)
