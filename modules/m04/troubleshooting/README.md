# Troubleshooting workflow

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use a reproducible hypothesis, evidence and verification sequence

## Prerequisites

[Error diagnostics](../error-diagnostics/README.md)

## Concepts

Troubleshooting is a controlled sequence: identify symptom, propose one hypothesis, reproduce in a bounded lab, collect evidence, apply minimal correction, verify outcome and record limitations. Change one factor at a time. A workaround without a verified result is not a proven fix.

## Examples

Preparation for every live activity: follow the [safe workspace](../../m00/safe-workspace/README.md) and [disposable environment](../../m03/environment/README.md) lessons in a new empty, verified regular directory and a dedicated non-elevated training account/session containing no real secrets. Verify the absolute location and each path component, use only trusted system executables resolved to verified absolute locations, and stop if a command fails unexpectedly. Do not reuse a previous lab or load personal profiles. If these conditions are not available, use only the fictional activity. These are instructional examples, not tested M04 evidence. Separate representative fixed cases for Linux Bash, macOS Bash/Zsh, Windows CMD and PowerShell 5.1/7 were verified in Sprint 06 CI (106 of 108 slots native; the two PowerShell 5.1 job slots remain illustrative only), as recorded in the [M04 specification](../../../docs/specs/processes-permissions/README.md); Git Bash, WSL, emulators and interactive job control are not certified.

Scenario: a fictional reader expects note.txt containing ready, but the file is absent. In a fresh verified empty directory, check the symptom without opening an unknown path.

Linux Bash/macOS Bash or Zsh: `test -f note.txt` then immediately `printf '%s\n' "$?"`. CMD: `if exist note.txt (echo present) else (echo missing)`. PowerShell 5.1/7: `Test-Path -LiteralPath 'note.txt' -PathType Leaf`. Hypothesis: missing fixture, not denied access. Confirm independently the path is absent and all parents are safe. If a file or link exists unexpectedly, stop and start a different fresh lab; do not overwrite.

Minimal correction: using the editor create only the absent note.txt with fictional text ready followed by a single normal line ending. Verify regular single-link file, identity, location and expected content. Repeat the same presence test, then read only that fixture: POSIX `cat note.txt`, CMD `type note.txt`, PowerShell `Get-Content -LiteralPath 'note.txt'`. Check status immediately as taught in the previous lesson, and exact text ready (line endings are platform dependent; do not normalize arbitrary content).

Independent fictional contrast: hypothesis=permission-denied; evidence=command-not-found; action=revise-hypothesis; correction=verify-known-tool-path; result=not-yet-verified. A second case requires new evidence, not elevated permission. No PATH changes needed in the first exercise.

## Expected results

Initial known absence yields POSIX nonzero, CMD missing, PowerShell False. After correction the same tests yield POSIX zero, CMD present, PowerShell True; the known fixture reads ready. This establishes the controlled missing-file diagnosis, not a universal diagnosis for every error. The fictional contrast remains unresolved until verified.

## Common errors

Do not alter multiple variables, overwrite existing files, change PATH or permissions globally, or interpret a successful command as proof of the original hypothesis without a before/after contrast. Do not hide unexpected failures.

## Safety

Use only a new verified disposable root and known absent fixture. Do not touch personal files, change system settings, elevate, access external network or collect secret-bearing logs. If guards fail, do not perform correction. Leave the lab intact if safe cleanup cannot be confirmed; never delete broadly.

## Guided activity

Write a five-field report: hypothesis=missing fixture; evidence=absence; cause=controlled missing file; correction=create only verified absent fixture; verification=presence plus ready. Add observed shell/platform, status, and limitation without private paths. For the fictional contrast, write revised hypothesis and next read-only check, not a false success.

## Summary

Prove a cause with a minimal controlled contrast, then verify the exact correction and report remaining uncertainty.

## Navigation

[Guide](../../../README.md) · [Previous: Error diagnostics](../error-diagnostics/README.md)
