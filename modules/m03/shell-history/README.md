# History and privacy

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use history while avoiding secret and personal data exposure

## Prerequisites

[Aliases and functions](../aliases/README.md)

## Concepts

History can retain command text in memory, files or a host-specific subsystem. Bash/Zsh history settings differ; PowerShell Get-History is session history while PSReadLine may persist its own history; CMD DOSKEY history is console-specific. Clearing one store is not a privacy guarantee.

## Examples

Create history.txt with two fictional lines: echo m03-fictional and echo done. Read this text fixture only; do not execute its contents. Actual interactive history is instructional and not read by CI.

POSIX: `cat history.txt`; CMD: `type history.txt`; PowerShell: `Get-Content -LiteralPath history.txt`.

POSIX: `tail -n 1 history.txt`; CMD: `for /f "skip=1 tokens=*" %I in (history.txt) do @echo %I`; PowerShell: `Get-Content -LiteralPath history.txt | Select-Object -Last 1`.

[Fixed evidence scope](../../../docs/specs/environment-configuration/README.md).

## Expected results

Full read returns both lines in order; partial read returns echo done. These are fixture-reading results, not proof of interactive history persistence.

## Common errors

Never put credentials on a command line or assume removing one history record removes logs, transcripts or backups.

## Safety

Use only a new verified disposable child environment; never inspect real secrets, personal profile/history files or persist settings. Close the child to discard process changes. Do not elevate. Fixed CI cases are separate from instructional examples; no Git Bash, WSL, emulator or interactive-history certification.

## Guided activity

Explain which fictional line could represent accidental disclosure; propose a safer credential input mechanism without using a credential.

## Summary

History is sensitive data; use controlled fictional examples.

## Navigation

[Guide](../../../README.md) · [Aliases and functions](../aliases/README.md) · [Environment diagnostics](../environment-diagnostics/README.md)
