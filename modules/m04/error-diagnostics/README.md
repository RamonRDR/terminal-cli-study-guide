# Error diagnostics

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Classify command-not-found, access and path errors

## Prerequisites

[Basic network diagnostics](../network-diagnostics/README.md)

## Concepts

Missing executable, missing path and denied access are different failure classes. Exit code, stderr and structured error type complement each other; text may be localized. A failed lookup is not proof a program failed to run. PowerShell distinguishes nonterminating errors, terminating errors and native process exit codes.

## Examples

Preparation for every live activity: follow the [safe workspace](../../m00/safe-workspace/README.md) and [disposable environment](../../m03/environment/README.md) lessons in a new empty, verified regular directory and a dedicated non-elevated training account/session containing no real secrets. Verify the absolute location and each path component, use only trusted system executables resolved to verified absolute locations, and stop if a command fails unexpectedly. Do not reuse a previous lab or load personal profiles. If these conditions are not available, use only the fictional activity. These are instructional examples, not tested M04 evidence. Separate representative fixed cases for Linux Bash, macOS Bash/Zsh, Windows CMD and PowerShell 5.1/7 were verified in Sprint 06 CI (106 of 108 slots native; the two PowerShell 5.1 job slots remain illustrative only), as recorded in the [M04 specification](../../../docs/specs/processes-permissions/README.md); Git Bash, WSL, emulators and interactive job control are not certified.

In the fresh verified workspace confirm missing.txt is absent and use only lookup, never execute the fictional command. Linux Bash/macOS Bash or Zsh: `command -v m04-absent-command` then immediately `printf '%s\n' "$?"`; `test -e missing.txt` then immediately `printf '%s\n' "$?"`. Compare with `command -v printf` and a verified existing fictional file. If the fictional command is found, stop; do not run it.

CMD: use verified absolute system where.exe for the illustrated lookup `where.exe m04-absent-command`, then immediately `echo %ERRORLEVEL%` on a separate command line (not a parenthesized batch block with premature expansion). `if exist missing.txt (echo present) else (echo missing)` is a presence test with explicit text, not proof of permission or a known nonzero status. Compare with an independently verified existing file; if the absent lookup finds a command, stop. In CMD, before the observed command, run `set "ERRORLEVEL="` so that no inherited environment variable named ERRORLEVEL hides the dynamic value; `%ERRORLEVEL%` expands to the last exit code only while command extensions are enabled (the default; do not start CMD with `/e:off`).

PowerShell 5.1/7: `Get-Command 'm04-absent-command' -ErrorAction Stop` in a local try/catch, inspect only the error type, never execute the discovered command. `Test-Path -LiteralPath 'missing.txt'` should return False for the known absent path; compare with a verified existing file. `$?` describes last operation success, `$LASTEXITCODE` native process exit code, which can be stale after a cmdlet. Inspect status immediately, do not infer native exit code from a cmdlet error.

Fictional access error: category=access-denied, target=owned-fixture, status=nonzero, bytes=unchanged. Compare with missing-path and command-not-found categories. Do not deliberately deny access by modifying an ACL, elevate, or use a protected real path. If native denial cannot be safely reproduced without elevation, keep it fictional.

## Expected results

Missing lookup is non-success in the relevant command, absent path false or nonzero depending on shell, and a positive contrast distinguishes the expected failure. The fictional access-denied record illustrates a different class; it is not proof of an observed native denial. Localized error strings can differ.

## Common errors

Do not treat every nonzero as permission denied, inspect a stale status, rely on English message fragments, or assume Test-Path False establishes why. Do not run a command merely because a lookup found it.

## Safety

Use only fixed fictional names and absent paths inside the verified lab. Do not execute an unknown program, change real permissions, expose stderr containing paths or secrets, or use admin. Treat unexpected errors as stop conditions; record category and status, not raw output.

## Guided activity

Given three fictional reports (lookup failed; known missing file; owned fixture access denied), classify each and propose a read-only positive contrast. Explain which evidence is observed and which is fictional. If live practice safe, perform only the fixed lookup/presence tests.

## Summary

Classify failures by discriminating evidence and immediate status, not by translated text alone.

## Navigation

[Guide](../../../README.md) · [Previous: Basic network diagnostics](../network-diagnostics/README.md) · [Next: Troubleshooting workflow](../troubleshooting/README.md)
