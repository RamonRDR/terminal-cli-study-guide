# Quoting and escaping

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Predict literal and expanded arguments across shells

## Prerequisites

[Help and discovery](../help-discovery/README.md)

## Concepts

Quotes protect spaces and control expansion. In Bash/Zsh, single quotes are literal and double quotes allow parameter expansion; backslash can escape a character. In PowerShell, single-quoted strings are literal (double a single quote inside), double quotes expand variables and the backtick is an escape character. CMD does not treat single quotes as grouping; double quotes and caret have context-dependent parsing, percent variables expand even inside double quotes. Native program argument parsing may add another layer. Avoid untrusted input in command strings.

## Examples

CMD (separate lines): `set "name=student"` then `echo %name%` then `echo ^&`. PowerShell: `$name = 'student'`; `Write-Output '$name'`; `Write-Output "$name"`. Bash/Zsh: `name=student`; `printf '%s\n' '$name' "$name"`. Use only the examples for your shell.

Examples are instructional expectations, not blanket compatibility claims. See the [evidence scope](../../../docs/specs/getting-started/README.md); only fixed runner cases are tested.

## Expected results

CMD prints student and an ampersand; PowerShell and Bash/Zsh show literal $name and expanded student on separate lines. CMD echo has its own syntax and may retain double quotes.

## Common errors

Single quotes in CMD are ordinary characters, not POSIX-style quoting. Unquoted expansion may split or glob in Bash; PowerShell native argument rules differ across versions. A dangling quote may cause a continuation prompt.

## Safety

Use fixed harmless data. Do not construct commands from untrusted text or use eval/Invoke-Expression. Cancel an accidental continuation with Ctrl+C rather than appending unknown text.

## Guided activity

Predict literal versus expanded output before running the appropriate example. Change student to a value containing a space and preserve it as one argument where applicable.

## Summary

Quoting is a shell-specific parsing rule, not a universal way to escape text.

## Navigation

[Guide](../../../README.md) · [Previous: Help and discovery](../help-discovery/README.md) · [Next: Exit status](../exit-status/README.md)
