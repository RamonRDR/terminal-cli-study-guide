# Environment variables

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Read environment variables without disclosing secrets

## Prerequisites

[Safe practice workspace](../../m00/safe-workspace/README.md)

## Concepts

Environment variables are process-level name/value settings inherited by child processes. Names are case-sensitive on POSIX; Windows names are generally case-insensitive. A missing value differs from an empty value where the shell supports that distinction.

## Examples

Use the verified workspace from M00. A new child inherits its parent's environment; clean-start flags are not a sandbox. Work only from a trusted, disposable training session/account with no real secrets or personal profile/history. If that condition cannot be established, stop and use the fictional text activity in the profiles lesson instead. Do not launch an interactive PowerShell or CMD from a personal account for this lab.

Create an ordinary home directory inside the verified workspace using the file manager, or verify the one already prepared. It must be empty before the first child; later nested children may reuse it only if it contains exclusively this lab's fictional data. In the workspace, launch one disposable child using only the matching shell below; verify these system executables before invoking them. On POSIX the explicit temporary home/history and removal of BASH_ENV/ENV apply only to the child; system startup code may still run. On Windows the disposable training account is required, because clean flags do not isolate the OS account or host history.

Bash: `/usr/bin/env -u BASH_ENV -u ENV HOME="$PWD/home" ZDOTDIR="$PWD/home" HISTFILE="$PWD/home/history" /bin/bash --noprofile --norc`; Zsh on macOS: `/usr/bin/env -u BASH_ENV -u ENV HOME="$PWD/home" ZDOTDIR="$PWD/home" HISTFILE="$PWD/home/history" /bin/zsh -f`. CMD: `"%SystemRoot%\System32\cmd.exe" /d /v:off`. From the matching PowerShell engine: Windows PowerShell `& "$PSHOME\powershell.exe" -NoProfile`; PowerShell 7 `& "$PSHOME\pwsh.exe" -NoProfile`.

Inside the child, remove only the exercise marker before reading; do not display its previous value. Stop if reset fails. POSIX: `unset M03_VALUE`; CMD: `set "M03_VALUE="`; PowerShell: `if (Test-Path Env:M03_VALUE) { Remove-Item Env:M03_VALUE -ErrorAction Stop }`. Verify absence without displaying a value: POSIX `test "${M03_VALUE+x}" != x` (status 0); CMD `if defined M03_VALUE (echo STOP) else echo ready`; PowerShell `Test-Path Env:M03_VALUE` (False). Proceed only when absent. Then use the read and assignment examples below; repeat the read after setting the fictional marker.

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
