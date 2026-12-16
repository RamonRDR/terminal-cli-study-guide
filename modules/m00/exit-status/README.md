# Exit status

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Read and interpret exit status without assuming identical syntax

## Prerequisites

[Quoting and escaping](../quoting-escaping/README.md)

## Concepts

Exit status communicates completion: native programs typically use zero for success, nonzero for other outcomes; exact meaning depends on the program. Read it immediately. CMD exposes ERRORLEVEL; Bash/Zsh expose `$?`; PowerShell `$LASTEXITCODE` reports the last native program's exit code and `$?` is a Boolean for the last operation. A cmdlet's errors are not interchangeable with native exit codes.

## Examples

CMD: run `cmd /d /c exit 7`, then separately `echo %ERRORLEVEL%`. PowerShell on Windows: run `cmd.exe /d /c exit 7`, then `$LASTEXITCODE`; use `Write-Output 'ok'` and inspect `$?` immediately for a successful cmdlet. Bash/Zsh: `(exit 7)` then `printf '%s\n' "$?"`. The parentheses isolate the exit from the interactive shell. In CMD, before the observed command, run `set "ERRORLEVEL="` so that no inherited environment variable named ERRORLEVEL hides the dynamic value; `%ERRORLEVEL%` expands to the last exit code only while command extensions are enabled (the default; do not start CMD with `/e:off`).

Examples are instructional expectations, not blanket compatibility claims. See the [evidence scope](../../../docs/specs/getting-started/README.md); only fixed runner cases are tested.

## Expected results

The native/child status should be 7; successful Write-Output yields True for `$?`. Do not infer a particular failure cause from 7 alone. Run commands as separate lines.

## Common errors

Running another command before reading status may overwrite it. PowerShell's `$?` is not the integer `$?` of Bash. In CMD, percent expansion inside a compound line can happen too early.

## Safety

Exit only a child process/subshell as shown; do not exit the interactive shell accidentally. Do not use status as a reason to blindly retry a destructive operation.

## Guided activity

Run the child-exit example with 0 and 7 in your shell; record the immediate status each time and explain what can and cannot be inferred.

## Summary

Check status immediately, distinguish native codes from shell-specific success indicators, and consult the command documentation.

## Navigation

[Guide](../../../README.md) · [Previous: Quoting and escaping](../quoting-escaping/README.md) · [Next: Safe practice workspace](../safe-workspace/README.md)
